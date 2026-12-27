#!/usr/bin/env python3
"""Can a hidden spin-0 pole spoil gamma -> 1 on the crossing?  A check of thread entry 8109542669 on items 757 and 759.

Metric Om(y)^-2 [eta (1 + N) + (1 + S)_ij dy dy], y four hidden lengths, fields phi_i = y_i + xi_i, H = 6 Hess Om/Om,
w = Om^-6, V = sum of w, alpha = xi.grad log Om, u_li = 2 d_l xi_i - S_li - 2 alpha delta_li, div_w q = div(w q)/w.
  P1 computed  second change of the action itself (numbers on a valley with no symmetry): -(p^2 K + P)/4 on constrained
               shakings, K = S^2 + 2N^2 + 4 xi H xi, P = T^2/2 + 3Q^2 + u H u; what the constraints leave: one constant
  P2 computed  the two probe loads from the body's own action, its hidden push, and the two identities
  P3 computed  zero mass: loads constant; how the two norms of the one candidate grow (round valley)
  P4 computed  H^-1 against R^4 in all directions, thick, thinner, and in the variant with a thin plane
  P5 computed  round valley: constrained modes + spin 2 + the constant = the full static solution of tension_759.py
  P6 computed  far-off growth powers of spin 0 on the cone: 2 sqrt 3 and 2 sqrt 3 - 2 (round); 0.966 (crossing)
  P7 computed  V, 11.041, the Jensen bound, and the 1/r^3 coefficient c2 of spin 2
  P8 computed  spin 2 at finite r on a grid, 4 hidden directions, by Lanczos
READ: the note's formulas; tension_759.field (imported from the record, not copied) in P5.
ASSUMED: Einstein's law, first order, smooth walls (P1 to P5), no stress on the edges of thin walls.
Usage: spin0_759.py --selftest | --mutants       numpy, scipy; under a minute each
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "2")
import itertools
import math
import sys
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import scipy.linalg as la  # noqa: E402
import scipy.sparse as sp  # noqa: E402
import scipy.sparse.linalg as sl  # noqa: E402

REC = os.path.dirname(os.path.abspath(__file__))
MUT, I4 = set(), np.eye(4)
ETA = np.diag([-1.] + [1.] * 7)
ein = lambda s, *a: np.einsum(s, *a, optimize=True)
flip = lambda A: np.swapaxes(A, -1, -2)


# ------------------------------------------------------------------ P1, P2: a valley with no symmetry
_r = np.random.default_rng(3)
_B = [(lambda M: M @ M.T + .15 * I4)(_r.normal(size=(4, 4)) * .25) for _ in range(3)]
_C = [_r.normal(size=4) * .3 for _ in range(3)]


def val(y):
    """Om and its first two slopes"""
    o = [np.full(len(y), .5), 0, 0]
    for B, c in zip(_B, _C):
        z = y - c
        f = np.sqrt(1 + ein("pi,ij,pj->p", z, B, z))
        g = z @ B / f[:, None]
        o = [o[0] + f, o[1] + g, o[2] + (B - g[:, :, None] * g[:, None, :]) / f[:, None, None]]
    return o


def slope(f, y, h=1e-3):
    """slopes of f(y), the new index first after the point"""
    return np.stack([(8 * (f(y + h * e) - f(y - h * e)) - f(y + 2 * h * e) + f(y - 2 * h * e)) / 12 / h for e in I4], 1)


def lag(g, dg, ph, dph):
    """sqrt(-g) [R in its first-slope form - H dphi dphi - 2 U] in eight directions"""
    gi, O = np.linalg.inv(g), val(ph)
    low = (np.einsum("pbca->pabc", dg) + np.einsum("pcba->pabc", dg) - dg) / 2
    G = ein("pad,pdbc->pabc", gi, low)
    t = np.einsum("paab->pb", G)
    U = 3 * O[0] * np.einsum("pii->p", O[2]) - 21 * (O[1] ** 2).sum(1)
    k = ein("pab,pai,pbj,pij->p", gi, dph, dph, 6 * O[2] / O[0][:, None, None])
    return np.sqrt(-np.linalg.det(g)) * (ein("pab,pcad,pdbc->p", gi, G, G) - ein("pab,pcab,pc->p", gi, G, t) - k - 2 * U)


def mesh(n=8, s=.75):
    x, w = np.polynomial.hermite.hermgauss(n)
    Y = np.stack(np.meshgrid(*[x * s] * 4, indexing="ij"), -1).reshape(-1, 4)
    W = np.exp(sum(np.meshgrid(*[np.log(w) + x * x + math.log(s)] * 4, indexing="ij")).ravel())
    k = (Y ** 2).sum(1) < 14
    return Y[k], W[k]


def bump(shape, seed):
    r = np.random.default_rng(seed)
    a, b = r.normal(size=shape), r.normal(size=(4,) + shape)
    if len(shape) == 2:
        a, b = a + a.T, b + flip(b)
    return lambda y: np.exp(-(y ** 2).sum(1)).reshape((-1,) + (1,) * len(shape)) * (a + np.tensordot(y, b, 1))


def constrained(seed):
    """any S; N and xi from gravity's rules 2N + S = 0 and div_w S - grad N = 2 H xi"""
    Sf = bump((4, 4), seed)

    def f(y):
        S, dS, O = Sf(y), slope(Sf, y), val(y)
        q = np.einsum("pjij->pi", dS) + np.einsum("piqq->pi", dS) / 2 - 6 * ein("pij,pj->pi", S, O[1]) / O[0][:, None]
        x = np.linalg.solve(12 * O[2] / O[0][:, None, None], q[:, :, None])[:, :, 0]
        return -np.einsum("pii->p", S) / 2, S, x
    return f


def moved(z):
    """relabelling y by z(y): no physics"""
    def f(y):
        O, Z, dZ = val(y), z(y), slope(z, y)
        al = (Z * O[1]).sum(1) / O[0]
        return -2 * al, dZ + flip(dZ) - 2 * al[:, None, None] * I4, Z
    return f


def jets(f, y):
    return f(y), [slope(lambda q, m=m: f(q)[m], y, 2e-3) for m in range(3)]


def change(a, b, Y, W, p):
    """mixed second change of the action, mean over the phase of cos(p x)"""
    O, n, tot, h = val(Y), len(Y), 0., 1e-3

    def act(e, d, c, s):
        (N, S, x), (dN, dS, dx) = [[e * q + d * r for q, r in zip(a[i], b[i])] for i in (0, 1)]
        g, dg, dp = np.broadcast_to(ETA, (n, 8, 8)).copy(), np.zeros((n, 8, 8, 8)), np.zeros((n, 8, 4))
        g[:, :4, :4] *= (1 + c * N)[:, None, None]
        g[:, 4:, 4:] += c * S
        dg[:, 1, :4, :4], dg[:, 1, 4:, 4:] = s * N[:, None, None] * ETA[:4, :4], s * S
        dg[:, 4:, :4, :4], dg[:, 4:, 4:, 4:] = c * dN[:, :, None, None] * ETA[:4, :4], c * dS
        i2 = O[0] ** -2.
        dg = dg * i2[:, None, None, None]
        dg[:, 4:] += (-2 * O[0] ** -3)[:, None, None, None] * O[1][:, :, None, None] * g[:, None]
        dp[:, 4:], dp[:, 1] = I4 + c * dx, s * x
        return W @ lag(g * i2[:, None, None], dg, Y + c * x, dp)
    for t in (0., math.pi / 2):
        c, s = math.cos(t), -p * math.sin(t)
        if t == 0. or p:
            tot += (act(h, h, c, s) - act(h, -h, c, s) - act(-h, h, c, s) + act(-h, -h, c, s)) / 4 / h ** 2 / 2
    return tot


def TQu(f, y):
    (N, S, x), (dN, dS, dx) = jets(f, y)
    O = val(y)
    k, h = O[1] / O[0][:, None], O[2] / O[0][:, None, None]
    P = ein("pij,pj->pi", S, k) + (2 if "P1" not in MUT else 1) * ein("pij,pj->pi", h, x)
    al = (x * k).sum(1)
    T = dS - np.swapaxes(dS, 1, 2) - np.einsum("lj,pi->plij", I4, P) + np.einsum("ij,pl->plij", I4, P)
    return T, dN + P, 2 * dx - S - 2 * al[:, None, None] * I4, h, k, al


def p1():
    Y, W = mesh()
    O = val(Y)
    w = O[0] ** -6.
    a, z, fr = jets(constrained(1), Y), jets(moved(bump((4,), 21)), Y), jets(lambda y: (
        bump((), 31)(y), bump((4, 4), 32)(y), bump((4,), 33)(y)), Y)
    n = jets(lambda y: (bump((), 41)(y), np.zeros((len(y), 4, 4)), np.zeros((len(y), 4))), Y)
    (N, S, x), _ = a
    T, Q, u, h, _, _ = TQu(constrained(1), Y)
    K = W @ (w * ((S * S).sum((1, 2)) + 2 * N * N + 24 * ein("pi,pij,pj->p", x, h, x)))
    P = W @ (w * ((T * T).sum((1, 2, 3)) / 2 + 3 * (Q * Q).sum(1) + 6 * ein("pli,pij,plj->p", u, h, u)))
    q = 1.3
    v0 = change(a, a, Y, W, 0.)
    k0 = (change(a, a, Y, W, q) - v0) / q ** 2
    rel = [4 * k0 / K + 1, 4 * v0 / P + 1]
    big = abs(change(fr, fr, Y, W, 0.))
    mid = math.sqrt(big * abs(v0))
    null = [change(z, fr, Y, W, 0.) / big, change(z, a, Y, W, q) / mid, change(n, a, Y, W, 0.) / mid]
    tr = W @ (w * n[0][0] * (2 * fr[0][0] + np.einsum("pii->p", fr[0][1])))
    kn = (change(n, fr, Y, W, q) - change(n, fr, Y, W, 0.)) / q ** 2 / tr
    ok = abs(rel[0]) < 1e-5 and abs(rel[1]) < 2e-3 and max(map(abs, null)) < .02 and abs(kn - .75) < 1e-5
    return ok, "second change of the action = -(p^2 K + P)/4 (off by %.0e, %.0e); relabellings and N alone drop out " \
        "(%.3f %.3f %.3f of 1, from the coarse mesh); N against 2N + S: %.6f" % (*map(abs, rel), *null, kn)


def p2():
    y0 = np.array([[.31, -.42, .53, .24]])
    f = constrained(7)
    N, S, x = f(y0)
    w6 = lambda y: val(y)[0] ** -6.
    k0 = val(y0)[1] / val(y0)[0][:, None]
    al = (x * k0).sum()
    divw = np.trace(slope(lambda y: f(y)[2], y0)[0]) - 6 * al
    want0, wantm = N[0] + 2 * al, -divw
    q = -.25 if "P2" not in MUT else -.5               # the body's action carries D^q; the metric factor is D^(2q)

    def mass(e, q, stretch=None):
        y = y0.copy()
        for _ in range(30):                            # sit where phi = its old value
            y = y0 - e * f(y)[2]
        O, (Ny, Sy, _) = val(y)[0][0], f(y)
        gi = O ** 2 * np.linalg.inv(I4 + e * Sy[0] + (0 if stretch is None else stretch))
        d = I4 + e * slope(lambda z: f(z)[2], y)[0]
        D = np.linalg.det(d.T @ gi @ d) / val(y0)[0][0] ** 8
        return math.sqrt(1 + e * Ny[0]) / O * D ** q
    got = [2 * (mass(1e-4, r) - mass(-1e-4, r)) / 2e-4 / mass(0, r) for r in (0., q)]
    s = 1e-5 * np.outer(I4[0], I4[0])                  # b/rho from the same action: -2 dlog(mass)/d g_11
    b = [-2 * math.log(mass(0, r, s) / mass(0, r, -s)) / 2e-5 for r in (0., q)]
    L0 = lambda y: f(y)[0] + 2 * (f(y)[2] * val(y)[1]).sum(1) / val(y)[0]
    _, Q, u, _, k, _ = TQu(f, y0)
    one = np.abs(slope(L0, y0)[0] - Q[0] - u[0] @ k[0]).max()
    two = abs(want0 - wantm - np.trace(u[0]) / 2)
    ok = abs(got[0] - want0) < 1e-5 and abs(got[1] - wantm) < 1e-5 and abs(b[1] + .5) < 1e-4 and abs(b[0]) < 1e-9
    return ok and max(one, two) < 1e-6 and w6(y0)[0] > 0, "L0 %.5f for %.5f, L- %.5f for %.5f, b/rho = %.3f and %.3f; " \
        "identities off by %.0e and %.0e" % (got[0], want0, got[1], wantm, b[0], b[1], one, two)


# ------------------------------------------------------------------ P3, P4
def p3():
    y = np.random.default_rng(5).normal(size=(40, 4))
    c, lam = .7, lambda q: np.sin(q @ np.array([.3, .5, -.2, .4])) + (q[:, 0] * q[:, 1] + q[:, 2] ** 2) * .3
    z = moved(lambda q: slope(lam, q, 1e-2))
    T, Q, u, _, k, al = TQu(lambda q: (z(q)[0] + c, z(q)[1], z(q)[2]), y)
    flat = max(np.abs(T).max(), np.abs(Q).max(), np.abs(u).max())
    load = np.abs(z(y)[0] + c + 2 * al - c).max()
    # round valley Om = sqrt(1 + r^2): N -> c + ..., div_w xi = -c, c = 1; the norms up to R
    r = np.linspace(1e-3, 3e3, 1500001)
    h = r[1] - r[0]
    w = (1 + r * r) ** -3.
    F = np.cumsum(w * r ** 3) * h
    x = -F / (w * r ** 3)
    dx = np.gradient(x, h)
    a = x * r / (1 + r * r)
    Sr, St, N = 2 * dx - 2 * a, 2 * x / r - 2 * a, 1 - 2 * a
    s = np.cumsum(w * r ** 3 * (Sr ** 2 + 3 * St ** 2 + 2 * N ** 2)) * h
    e = np.cumsum(w * r ** 3 * 24 * x ** 2 / (1 + r * r) ** 2) * h
    i, j = np.searchsorted(r, 100.), np.searchsorted(r, 1000.)
    g = math.log10(s[j] / s[i])
    dl = (e[j] - e[i]) / math.log(10)
    ok = flat < 1e-5 and load < 1e-9 and abs(g - (2 if "P3" not in MUT else 0)) < .01 and abs(dl / 1.5 - 1) < .01
    return ok, "at rest and massless all squares vanish on N = c plus a relabelling (%.0e), load = c; its S, N norm " \
        "grows as R^%.3f, its xi norm only as %.3f log R" % (flat, g, dl)


def om(u, d, bare=True):
    """the reader's crossing in u = k y"""
    r2, c = (u * u).sum(1), 1 / (math.sqrt(1 + d * d) + 3 * d)
    F = [np.sqrt(u[:, i] ** 2 + d * d * (1 + r2)) for i in range(4)]
    O = 1 + c * sum(f - d for f in F)
    if bare:
        return O
    A = [d * d * I4 + np.outer(e, e) for e in I4]
    return O, c * sum((A[i] - (u @ A[i] / f[:, None])[:, :, None] * (u @ A[i] / f[:, None])[:, None, :])
                      / f[:, None, None] for i, f in enumerate(F))


def p4():
    rng = np.random.default_rng(1)
    v = np.abs(rng.normal(size=(20000, 4))) * rng.choice([0, .01, 1], size=(20000, 4), p=[.25, .15, .6])
    v = v[np.linalg.norm(v, axis=1) > 0]
    v /= np.linalg.norm(v, axis=1)[:, None]
    top = {}
    for d in (.25, .05, .01):
        for R in (1e2, 1e4):
            O, h = om(R * v, d, False)
            top[d, R] = (O / 6 / np.linalg.eigvalsh(h)[:, 0]).max() / R ** 4
    # our variant: Om = Z F(w/Z), Z = 1 + |z|/ell; off the plane H kills (Z, w)
    U = np.concatenate([1 + rng.exponential(2, (500, 1)), rng.normal(size=(500, 3)) * 3], 1)
    r2, h = (U * U).sum(1), 0
    for i in (1, 2, 3):
        A = .0625 * r2 + U[:, i] ** 2
        g = (.0625 * U + U[:, [i]] * I4[i]) / np.sqrt(A)[:, None]
        h = h + (.0625 * I4 + np.outer(I4[i], I4[i]) - g[:, :, None] * g[:, None, :]) / np.sqrt(A)[:, None, None]
    e = np.linalg.eigvalsh(h)
    flat = np.abs(e[:, 0] / e[:, 1]).max()
    ok = abs(top[.25, 1e4] - .832) < .01 and abs(top[.25, 1e2] / top[.25, 1e4] - 1) < .01
    ok = ok and abs(top[.01, 1e4] / top[.05, 1e4] / 25 - 1) < .03 and (flat < 1e-12) == ("P4" not in MUT)
    return ok, "H^-1 <= %.3f R^4 at d = 1/4, all directions; %.1f, %.0f at d = .05, .01 (as 1/d^2); variant with a " \
        "thin plane: lowest/next eigenvalue of H = %.0e" % (top[.25, 1e4], top[.05, 1e4], top[.01, 1e4], flat)


# ------------------------------------------------------------------ P5: the whole static answer, round valley
def static(p, n=4, d=.5, s=.05, M=4000):
    sys.path.insert(0, REC)
    import tension_759 as rec
    t, D_ = n - 1, sp.diags
    r = s / 3 * np.sinh(np.linspace(0, math.asinh(180 / p / s), M + 1))
    h, m = np.diff(r), (r[1:] + r[:-1]) / 2
    O, O1, O2, _, k, _ = rec.valley(m, d)
    dens = 2 * math.pi ** 2 * m ** t * O ** -6.
    wt = dens * h
    lo, up = sp.eye(M, M + 1, format="csr"), sp.eye(M, M + 1, k=1, format="csr")
    av, dd, Z = (lo + up) / 2, D_(1 / h) @ (up - lo), sp.csr_matrix((M, M + 1))
    put = lambda A, i: sp.hstack([A if j == i else Z for j in range(3)], format="csr")
    (a, b, x), (a1, b1, x1) = [[put(A, i) for i in range(3)] for A in (av, dd)]
    N, N1 = -(a + t * b) / 2, -(a1 + t * b1) / 2
    P, al = D_(O1 / O) @ a + D_(2 * O2 / O) @ x, D_(O1 / O) @ x
    ur, ut = 2 * x1 - a - 2 * al, D_(2 / m) @ x - b - 2 * al
    C = a1 + D_(t / m) @ (a - b) - D_(6 * O1 / O) @ a - N1 - D_(12 * O2 / O) @ x
    q = lambda B, c: B.T @ D_(wt * c) @ B
    A = q(b1 - D_(1 / m) @ (a - b) + P, t) + q(N1 + P, 3.) + q(ur, 6 * O2 / O) + q(ut, 6 * t * k / O)
    A = A + p * p * (q(a, 1.) + q(b, t) + q(N, 2.) + q(x, 24 * O2 / O))
    e = sp.lil_matrix((5, A.shape[0]))
    e[0, 2 * (M + 1)] = e[1, 0] = 1
    e[1, M + 1] = -1
    for i in range(3):
        e[2 + i, (i + 1) * (M + 1) - 1] = 1
    C = sp.vstack([D_(np.sqrt(wt)) @ C, e.tocsr()])
    nv, nc = A.shape[0], C.shape[0]
    lu = sl.splu(sp.bmat([[A, C.T], [C, -1e-14 * sp.identity(nc)]], format="csc"))
    D = np.exp(-m * m / 2 / s / s)
    D /= wt @ D
    L0, u0 = (wt * D) @ (N + 2 * al), (wt * D) @ (ur + t * ut)
    # spin 2 on the same mesh, less its held part, and the change of labels between the two pages
    f = 2 * math.pi ** 2 * r ** t * rec.valley(r, d)[0] ** -6.
    off = f[1:-1] / np.diff(m)
    G = la.solveh_banded(np.array([np.r_[0, -off], np.r_[off, 0] + np.r_[0, off] + p * p * wt]), wt * D)
    V = wt.sum()
    shift = 2 * (O1 / O) / (3 * dens) * np.cumsum(wt * (G - 1 / V / p / p))
    out, load = [], {}
    for push in (0., .5):                              # T = 1 = -rho, so b/rho = 0 and -1/2
        J = L0 - push * u0
        x_ = lu.solve(np.r_[J, np.zeros(nc)])[:nv]
        o = rec.field(p, n=n, d=d, s=s, M=M, push=push)
        # our record's N, less the constant -1/(6 p^2 V) x 2 that the rules fix
        const = 1 / (3 * V * p * p) if "P5" not in MUT else 0.
        out.append((o["N"] + const, 2 * ((wt * D) @ N) @ x_ + (wt * D) @ shift))
        load[push] = 2 * J @ x_, 2 * L0 @ x_
    return out, load


def p5(p=.3):
    out, load = static(p)
    far = static(.05)[1][0.][0]
    ok = all(abs(g / w_ - 1) < 4e-3 for g, w_ in out) and load[0.][0] > 0 and load[.5][0] > 0 > load[.5][1]
    ok = ok and abs(far - .961) < .002
    return ok, "round valley, p = %.1f: full solution %.4f, %.4f; modes %.4f, %.4f (b/rho = 0, -1/2). Exchange " \
        "0-0 %.3f (%.3f at p = .05: no pole), minus-minus %.1f, but 0-minus %.3f" % (
            p, out[0][0], out[1][0], out[0][1], out[1][1], load[0.][0], far, load[.5][0], load[.5][1])


# ------------------------------------------------------------------ P6: the cone far off
MON = [m for q in range(4) for m in itertools.product(range(q + 1), repeat=4) if sum(m) == q]
AT = {m: i for i, m in enumerate(MON)}
PR = [(i, j, AT[tuple(a + b for a, b in zip(x, y))]) for i, x in enumerate(MON) for j, y in enumerate(MON)
      if sum(x) + sum(y) <= 3]
PI, PJ, PK = map(np.array, zip(*PR))
SC = sp.csr_matrix((np.ones(len(PR)), (PK, np.arange(len(PR)))))


def mul(a, b):
    c = a[PI] * b[PJ]
    return (SC @ c.reshape(len(PR), -1)).reshape((len(MON),) + c.shape[1:])


def der(a, l):
    o = np.zeros_like(a)
    for i, m in enumerate(MON):
        if m[l]:
            o[AT[tuple(q - (j == l) for j, q in enumerate(m))]] = a[i] * m[l]
    return o


def power(a, e):
    x = a / a[0]
    x[0] = 0
    x2 = mul(x, x)
    o = e * x + e * (e - 1) / 2 * x2 + e * (e - 1) * (e - 2) / 6 * mul(x2, x)
    o[0] += 1
    return o * a[0] ** e


def sphere(n, cut=0.):
    x, w = np.polynomial.legendre.leggauss(n)
    x, w = (x + 1) / 2, w / 2
    z, wz = (np.r_[x * cut, cut + x * (1 - cut)], np.r_[w * cut, w * (1 - cut)]) if cut else (x, w)
    P, Q = [], []
    for f in range(4):
        ax = [(z, wz) if q == 0 else (x, w) for q in range(4) if q != f]
        g = np.stack(np.meshgrid(*[a[0] for a in ax], indexing="ij"), -1).reshape(-1, 3)
        v = np.insert(g, f, 1., axis=1)
        r = np.linalg.norm(v, axis=1)
        P.append(v / r[:, None])
        Q.append(16 * np.einsum("i,j,k->ijk", *[a[1] for a in ax]).ravel() / r ** 4)
    return np.concatenate(P), np.concatenate(Q)


def cone_round():
    """Om = |y|: all growths |y|^(2 + nu) of S that solve the massless constrained equations, S of degree 2 on the
    sphere, even in each y; the rr part follows from the radial rule.  q(nu) nu^2 is a polynomial of degree 6"""
    U, W = sphere(4)
    m = len(U)
    y = []
    for i in range(4):
        a = np.zeros((len(MON), m), complex)
        a[0], a[AT[tuple(int(j == i) for j in range(4))]] = U[:, i], 1
        y.append(a)
    r2 = sum(mul(a, a) for a in y)
    O = power(r2, .5)
    iO, h = power(O, -1.), [[der(der(O, i), j) for j in range(4)] for i in range(4)]
    g = [mul(der(O, i), iO) for i in range(4)]
    B = [(i, i, (a, a)) for i in range(4) for a in range(4)] + [
        (i, j, (i, j)) for i in range(4) for j in range(i + 1, 4)]
    E = lambda a: a[:, :, None]
    pinv = I4 - U[:, :, None] * U[:, None, :]          # Om'' and its half inverse, |y| = 1
    H, dh = pinv, np.array([[[der(h[i][j], l)[0] for l in range(4)] for j in range(4)] for i in range(4)])

    def squares(s):
        S = np.zeros((4, 4, len(MON), m, len(B)), complex)
        for b, (i, j, (p, q)) in enumerate(B):
            S[i, j, ..., b] = mul(mul(y[p], y[q]), power(r2, s / 2))
            S[j, i, ..., b] = S[i, j, ..., b]
        tr = lambda S: -sum(S[i, i] for i in range(4)) / 2
        rule = lambda S: [sum(der(S[i, j], j) - 6 * mul(S[i, j], E(g[j])) for j in range(4)) - der(tr(S), i)
                          for i in range(4)]
        f = mul(sum(mul(E(y[i]), c) for i, c in enumerate(rule(S))), E(power(r2, -1.))) * (-2 / 3 / s)
        S = S + np.array([[mul(f, E(mul(y[i], y[j]))) for j in range(4)] for i in range(4)])
        X = [mul(E(O), c) / 12 for c in rule(S)]       # Om'' xi
        X0, S0, N = np.array([c[0] for c in X]), S[:, :, 0], tr(S)
        xi, g0 = ein("pij,jpb->ipb", pinv, X0), np.array([c[0] for c in g])
        P = ein("ijpb,jp->ipb", S0, g0) + 2 * X0
        dS = np.array([[[der(S[i, j], l)[0] for j in range(4)] for i in range(4)] for l in range(4)])
        T = dS - np.swapaxes(dS, 0, 1) - np.einsum("lj,ipb->lijpb", I4, P) + np.einsum("ij,lpb->lijpb", I4, P)
        al = ein("ipb,ip->pb", xi, g0)
        Hu = np.array([[2 * der(X[i], l)[0] - 2 * ein("jp,jpb->pb", dh[i, :, l], xi)
                        - ein("pj,jpb->pb", H[:, i], S0[l]) - 2 * al * H[:, i, l][:, None]
                        for i in range(4)] for l in range(4)])
        return T, np.array([der(N, l)[0] for l in range(4)]) + P, Hu, S0
    dot = lambda a, b: ein("p,...pb,...pc->bc", W, a, b)
    G = squares(1.7)
    M = sum(dot(x, x) for x in (G[0], G[1], G[3])).real
    l, v = np.linalg.eigh(M)
    R = v[:, l > 1e-9 * l[-1]] / np.sqrt(l[l > 1e-9 * l[-1]])
    z = 2 * np.exp(2j * math.pi * np.arange(8) / 8)
    sq = [squares(c) for c in z]
    qs = []
    for i in range(8):
        a, b = sq[i], sq[(i + 4) % 8]
        q = dot(b[0], a[0]) / 2 + 3 * dot(b[1], a[1]) + 6 * ein("p,lipb,pij,ljpc->bc", W, b[2], pinv, a[2])
        qs.append(z[i] ** 2 * (R.T @ q @ R))
    A = (np.fft.fft(np.array(qs), axis=0) / 8 / (2. ** np.arange(8))[:, None, None]).real
    n = R.shape[1]
    X, Y = np.zeros((6 * n, 6 * n)), np.eye(6 * n)
    X[:5 * n, n:] = np.eye(5 * n)
    X[5 * n:] = -np.concatenate(A[:6], 1)
    Y[5 * n:, 5 * n:] = A[6]
    e = la.eigvals(X, Y)
    return e[np.isfinite(e) & (abs(e.imag) < 1e-3) & (e.real > .05)].real


def lowest(k, d, deg=4, qm=4, n=8, round_=False):
    """lowest non-constant value mu of -(angular div_w grad) on the cone, functions even in each y"""
    u, W = sphere(n, .15)
    k = np.array(k, float)
    y = u / k
    R2 = (y * y).sum(1)
    O = np.sqrt(R2) if round_ else sum(np.sqrt(u[:, i] ** 2 + d * d) for i in range(4)) / (math.sqrt(1 + d * d) + 3 * d)
    w, B, G = W * O ** -6., [], []
    for m in itertools.product(range(0, deg + 1, 2), repeat=4):
        for q in range(qm + 1) if sum(m) == deg else ():
            f = np.prod(u ** np.array(m), axis=1) * R2 ** -float(q)
            B.append(f)
            G.append([k[i] * ((m[i] * f / u[:, i]) + (2 * q - deg) * u[:, i] * f) - 2 * q * y[:, i] * f / R2
                      for i in range(4)])
    B, G = np.array(B), np.array(G)
    S, K = ein("p,ap,bp->ab", w * R2, B, B), ein("p,aip,bip->ab", w * R2 ** 2, G, G)
    s = 1 / np.sqrt(np.diag(S))
    S, K = S * s * s[:, None], K * s * s[:, None]
    l, v = np.linalg.eigh(S)
    T = v[:, l > 1e-10] / np.sqrt(l[l > 1e-10])
    return np.linalg.eigvalsh(T.T @ K @ T)[:2]


def p6():
    e = cone_round()
    near = [np.abs(e - x).min() for x in (math.sqrt(12), math.sqrt(12) - 2)]
    mu0, mu = lowest(np.ones(4), 0, 2, 0, round_=True)[1], lowest([.1, 1, 1, 1], .25)
    nu = math.sqrt(4 + mu[1]) - 2
    ok = max(near) < 1e-3 and abs(mu0 - 8) < 1e-6 and abs(mu[0]) < 1e-9
    ok = ok and abs(nu - (.966 if "P6" not in MUT else 0)) < .002
    return ok, "round cone: S grows as R^(2 + nu), nu = 2 sqrt 3 and 2 sqrt 3 - 2 (off %.0e, %.0e); crossing d = 1/4, " \
        "ell/a = 10: mu = %.3f, nu = sqrt(4 + mu) - 2 = %.3f, so relative order r^-%.2f" % (*near, mu[1], nu, 2 + 2 * nu)


# ------------------------------------------------------------------ P7, P8: numbers (lengths in a, ell/a = 10)
K10 = np.array([.1, 1, 1, 1])


def box(x, w):
    g = np.stack(np.meshgrid(*[x] * 4, indexing="ij"), -1).reshape(-1, 4)
    return g, 16 * np.einsum("i,j,k,l->ijkl", w, w, w, w).ravel()


def share(d, n=32):
    x, w = np.polynomial.legendre.leggauss(n)
    x, w = (x + 1) / 2, w / 2
    g, W = box(x * x / (1 - x), (2 * x * (1 - x) + x * x) / (1 - x) ** 2 * w)
    return float(W @ om(g, d) ** -6.)


def tail(d, n=28, L=30.):
    """c2 = sum of (homogeneous Om)^-6 over the unit sphere of y, over 4 V; spin 2 at r is 1 + c2/r^2"""
    x, w = np.polynomial.legendre.leggauss(n)
    x, w = (x + 1) / 2, w / 2
    g, W = box(x * x * L, 2 * x * L * w)
    q, r2 = ((g / K10) ** 2).sum(1), (g * g).sum(1)
    O = sum(np.sqrt(g[:, i] ** 2 + d * d * r2) for i in range(4)) / (math.sqrt(1 + d * d) + 3 * d)
    return float(W @ (q * np.exp(-O))) / 120 / 4


def jensen(V, d=.25, s=8., r=1.):
    x, w = np.polynomial.legendre.leggauss(24)
    L = 6 / math.sqrt(s)
    g, W = box((x + 1) / 2 * L, w / 2 * L)
    D, W = np.exp(-s * (g * g).sum(1)), W * om(g, d) ** -6.
    all_ = V * (W @ D ** 2) / (W @ D) ** 2             # V x the whole spin-2 measure, the held wave (1) in it
    m2 = V * (W @ (4 * s * s * (g * g @ K10 ** 2) * D ** 2)) / (W @ D) ** 2 / (all_ - 1)
    x = r * math.sqrt(m2)
    c = 4 / 3 if "P7" not in MUT else 1.
    return 1 + c * (all_ - 1) * (1 + x) * math.exp(-x), all_, m2


def p7():
    V = share(.25, 40)
    j, all_, m2 = jensen(V)
    c0, c2 = tail(0.) / (2 / 15), tail(.25) / V
    ok = abs(V - 1.472141) < 1e-5 and abs(V * 7.5 - 11.041) < 1e-3 and abs(j - 1.828) < 1e-3
    ok = ok and abs(c0 / 51.5 - 1) < 1e-3 and abs(c2 - 37.27) < .02
    return ok, "V/(ell a^3) = %.6f = %.3f x 2/15; Jensen at r = a: %.4f (measure %.3f, mean m^2 %.2f/a^2); c2 = %.2f " \
        "a^2 at d = 1/4 (thin %.2f for 51.5)" % (V, V * 7.5, j, all_, m2, c2, c0)


def spin2(N=16, steps=2400, d=.25, top=(150., 400., 400., 400.), h0=.3, s=8., rs=(1., 10., 30.)):
    """V x (the measure of all massive spin-2 waves on the body, by Lanczos on a graded grid) summed at each r"""
    e = [h0 * np.sinh(np.linspace(0, math.asinh(t / h0), N + 1)) for t in top]
    sh = lambda v, i: v.reshape([-1 if j == i else 1 for j in range(4)])
    C, H = [sh((q[1:] + q[:-1]) / 2, i) for i, q in enumerate(e)], [sh(np.diff(q), i) for i, q in enumerate(e)]

    def wgt(X):
        r2, c = sum(x * x for x in X), 1 / (math.sqrt(1 + d * d) + 3 * d)
        o = 1 + c * sum(np.sqrt(x * x + d * d * (1 + r2)) - d for x in X)
        return o ** (-6. if "P8" not in MUT else -5.)
    W = 16 * H[0] * H[1] * H[2] * H[3] * wgt(C)
    V, sW, F = W.sum(), np.sqrt(W), []
    for i in range(4):
        X = list(C)
        X[i] = sh(e[i][1:-1], i)
        area = 16.
        for j in range(4):
            area = area * H[j] if j != i else area
        F.append(K10[i] ** 2 * area * wgt(X) / sh(np.diff(C[i].ravel()), i))
    cut = [[tuple(slice(a, b) if j == i else slice(None) for j in range(4)) for a, b in ((1, None), (None, -1))]
           for i in range(4)]

    def mat(x):
        g, o = x / sW, np.zeros_like(x)
        for i, (hi, lo) in enumerate(cut):
            f = F[i] * (g[hi] - g[lo])
            o[hi] += f
            o[lo] -= f
        return o / sW
    D = np.exp(-s * sum(x * x for x in C))
    z = sW / math.sqrt(V)
    v = sW * D / (W * D).sum()
    v -= (v * z).sum() * z
    n2 = (v * v).sum()
    v, old, b, al, be = v / math.sqrt(n2), 0, 0., [], []
    for _ in range(steps):
        q = mat(v) - b * old
        al.append((q * v).sum())
        q -= al[-1] * v
        q -= (q * z).sum() * z
        b = math.sqrt((q * q).sum())
        be.append(b)
        old, v = v, q / b
    l, Q = la.eigh_tridiagonal(np.array(al), np.array(be[:-1]))
    wt, m = V * n2 * Q[0] ** 2, np.sqrt(np.maximum(l, 0))
    return [float(wt @ np.exp(-m * r)) for r in rs], float(wt @ ((1 + m) * np.exp(-m))), V


def p8():
    d, f, V = spin2()
    g = [(1 + 2 / 3 * x) / (1 + 4 / 3 * x) for x in d]
    ok = abs(d[2] * 900 - 27.64) < .3 and abs(f - 2.82) < .03 and abs(g[2] - .980) < .001
    return ok, "coarse grid 16^4: r^2 x massive spin 2 = %.2f, %.2f at 10a, 30a (once on 24^4: 28.7, 32^4: 29.1); " \
        "spin 2 alone Psi/Phi = %.3f, %.4f; force at r = a %.2f x far law" % (
            d[1] * 100, d[2] * 900, g[1], g[2], 1 + 4 / 3 * f)


CHECKS = [("P%d" % (i + 1), f) for i, f in enumerate((p1, p2, p3, p4, p5, p6, p7, p8))]


def main():
    good, mutants = 0, "--mutants" in sys.argv
    only = [a for a in sys.argv[1:] if a.startswith("P")]
    todo = [c for c in CHECKS if not only or c[0] in only]
    for n, f in todo:
        MUT.clear()
        if mutants:
            MUT.add(n)
        ok, txt = f()
        good += bool(ok) != mutants
        print("%-3s %s" % (n, ("NOT caught" if ok else "caught") if mutants else ("ok    " if ok else "FAIL  ") + txt),
              flush=True)
    print("%d of %d%s" % (good, len(todo), " mutants caught" if mutants else ""))
    sys.exit(good != len(todo))


if __name__ == "__main__":
    main()
