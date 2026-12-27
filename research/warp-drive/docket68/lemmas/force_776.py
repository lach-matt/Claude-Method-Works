#!/usr/bin/env python3
"""Check of thread entry 8124188876, points 1, 2 and the last paragraph (deriving G is left out).  All own code.

Closed model: metric F(y)^-2 [eta + k], y on a round four-sphere of radius 1 (h), four fields phi = y + xi with target
H = 3h + 6 Hess F/F and U = 3F Lap F - 21|dF|^2, F = 1 + eps g, 2g = c1 x1^2 + x2^2 + x3^2 + x4^2 + A(1-z)^2.
The second change of the whole action is built from the 8D metric, no gauge fixed, on polynomials in (x1, z).  A still
source goes as cos(p x).  Loads are for 4D mass 1:  1/2 T^AB (k - L_xi g)_AB with the exchange, 1/2 T^AB k_AB without.
  K1  computed  F, H, U solve the first-order equations; every relabelling of the hidden places is a null vector
  K2  computed  -J in the four fields' equation makes each load label-free, dust or with hidden stress; without it, not
  K3  computed  with it the whole first-order set is solvable at four depths, and reciprocal; without it, not solvable
  K4  computed  the direct answer = graviton + 4/3 x tensor modes + scalar modes, with products of the two bodies' loads
  K5  computed  the force factor R(r) for like and unlike depths
  K6  computed  the size mode: round -0.002618, +0.026714; quadratic warp with 0.01 on one axis -0.003429, +0.023776
  K7  computed  the map's equation alone, metric frozen: -2 and 0 are among its eigenvalues.  3h + 6 Hess F/F > 0
  K8  exact     conservation along a sheet phi = const: (N V p)' = -rho V N'; at fixed y it is off by rho xi'.dlnF
  K9  exact, computed  the fixed lift needs b = -D4/2 in each direction and then J = 0; without it the size responds
  K10 exact     2/5 as a linear programme; 1/4 if all streams run one way; visible pressure moves it; held lump: 0
  K11 computed  crossing: R = 1 + W/(V r^2), W/V = 149.1 a^2 (d = 1/4, ell = 10a); spin 2 alike at every depth
Assumed: Einstein's law, first order (K8: exact), no quantum terms, still bodies.  READ: Om of 757; the entry.
Usage: force_776.py --selftest | --mutants        numpy, scipy, sympy
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import math
import sys
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import scipy.linalg as la  # noqa: E402
import sympy as sp  # noqa: E402

MUT, I4 = set(), np.eye(4)
SG = np.array([-1.] + [1.] * 7)
TYPES = ("Nt", "Ns", "E", "Y1", "Y2", "S0", "S1", "S2", "S3", "X1", "X2")
PAIR = ((6, 0, 0), (7, 0, 1), (8, 1, 1))


def ein(s, *a):
    return np.einsum(s, *a, optimize=True)


# ------------------------------------------------------------------ polynomials in (x1, z) as dictionaries
def monos(n):
    return [(i, d - i) for d in range(n + 1) for i in range(d + 1)]


def mul(a, c):
    o = {}
    for (i, j), u in a.items():
        for (k, m), v in c.items():
            o[i + k, j + m] = o.get((i + k, j + m), 0) + u * v
    return o


def der(a, q):
    return {((i - 1, j) if q == 0 else (i, j - 1)): v * (i, j)[q] for (i, j), v in a.items() if (i, j)[q]}


def val(a, x, z):
    return sum((v * x ** i * z ** j for (i, j), v in a.items()), np.zeros_like(x))


def warp(A, eps, c1=1.):
    e = eps / 2
    return {(0, 0): 1 + e * (1 + A), (2, 0): e * (c1 - 1), (0, 2): e * (A - 1), (0, 1): -eps * A}


# ------------------------------------------------------------------ the second change of the action
class Ball:
    """fields q(x1, z) T, T built of t1 = grad x1, t2 = grad z and h.  k_tt = -Nt, k_xx = Ns + E'', k_yy = k_zz = Ns,
    k_xa = d_x Y_a, k_ab = S0 h + S1 t1t1 + S2 t1t2 + S3 t2t2, xi = X1 t1 + X2 t2,
    all alike under turns of x2, x3, x4"""
    def __init__(s, F, n=6, m=12, six=6.):
        s.F, s.six = F, six
        c, w = np.polynomial.legendre.leggauss(m)
        k = np.arange(1, m + 1) * math.pi / (m + 1)
        Z, C = np.meshgrid(c, np.cos(k), indexing="ij")
        s.X, s.Z = (np.sqrt(1 - Z * Z) * C).ravel(), Z.ravel()
        s.W = 4 * math.pi * np.outer(w * (1 - c * c), math.pi / (m + 1) * np.sin(k) ** 2).ravel()
        deg = dict(zip(TYPES, (n, n, n, n - 1, n - 1, n, n - 2, n - 2, n - 2, n - 1, n - 1)))
        s.cols = [(i, q) for i, t in enumerate(TYPES) for q in monos(deg[t])]
        s.ty = np.array([c[0] for c in s.cols])
        s.B = np.zeros((len(s.X), 33, len(s.cols)))
        for c, (t, q) in enumerate(s.cols):
            p = {q: 1.}
            s.B[:, 3 * t, c], s.B[:, 3 * t + 1, c], s.B[:, 3 * t + 2, c] = [
                val(a, s.X, s.Z) for a in (p, der(p, 0), der(p, 1))]
        X, Z, a = s.X, s.Z, np.sqrt(1 - s.X ** 2)
        s.t = np.zeros((len(X), 2, 4))                 # t1, t2 in an orthonormal frame
        s.t[:, 0, 0], s.t[:, 1, 0], s.t[:, 1, 1] = a, -X * Z / a, np.sqrt(np.maximum(1 - X * X - Z * Z, 0)) / a
        s.x = np.stack([X, Z], 1)
        s.Fv = val(F, X, Z)
        s.f = ein("nia,ni->na", s.t, np.stack([val(der(F, q), X, Z) for q in (0, 1)], 1)) / s.Fv[:, None]
        s.w = s.Fv ** -6.
        s.V = s.W @ s.w
        x, z = sp.symbols("x z")
        f, v = sum(sp.nsimplify(c) * x ** i * z ** j for (i, j), c in F.items()), (x, z)
        d1 = [sp.diff(f, q) for q in v]
        d2 = [[sp.diff(q, r) for r in v] for q in d1]
        g = [[int(i == j) - v[i] * v[j] for j in (0, 1)] for i in (0, 1)]
        e, two = x * d1[0] + z * d1[1], [(i, j) for i in (0, 1) for j in (0, 1)]
        lap = sum(d2[i][j] * g[i][j] for i, j in two) - 4 * e
        U = 3 * f * lap - 21 * sum(d1[i] * d1[j] * g[i][j] for i, j in two)
        out = [r for q in (3 - six * e / f, six * d2[0][0] / f, six * d2[0][1] / f, six * d2[1][1] / f, U)
               for r in (q, sp.diff(q, x), sp.diff(q, z), sp.diff(q, x, 2), sp.diff(q, x, z), sp.diff(q, z, 2))]
        r = sp.lambdify((x, z), out, "numpy", cse=True)(X, Z)
        s.r = np.array([np.broadcast_to(q, X.shape) for q in r]).reshape(5, 6, -1)
        s.b0 = np.array([[s.r[1, 0], s.r[2, 0]], [s.r[2, 0], s.r[3, 0]]]).transpose(2, 0, 1)
        s.H = s.r[0, 0][:, None, None] * I4 + ein("nij,nia,njb->nab", s.b0, s.t, s.t)

    def fields(s, p, ph):
        N, t, c, sn = len(s.X), s.t, math.cos(ph), math.sin(ph)
        k, D = np.zeros((N, 33, 8, 8)), np.zeros((N, 33, 8, 8, 8))
        xi, Dx, xd = np.zeros((N, 33, 4)), np.zeros((N, 33, 4, 4)), np.zeros((N, 33, 4))

        def put(ty, T, DT, cv, cd):                    # q(y) T cv(x); the slope along x brings cd
            i = 3 * ty
            k[:, i] += cv * T
            D[:, i, 4:] += cv * DT
            D[:, i, 1] += cd * T
            for j in (0, 1):
                D[:, i + 1 + j, 4:] += cv * ein("nc,nab->ncab", t[:, j], T)
        none = np.zeros((N, 4, 8, 8))
        for ty, e, amp in ((0, (0,), -1), (1, (1, 2, 3), 1), (2, (1,), -p * p)):
            T = np.zeros((N, 8, 8))
            for q in e:
                T[:, q, q] = amp
            put(ty, T, none, c, -p * sn)
        hess = [-s.x[:, j, None, None] * I4 for j in (0, 1)]
        for j in (0, 1):
            T, DT = np.zeros((N, 8, 8)), np.zeros((N, 4, 8, 8))
            T[:, 1, 4:] = T[:, 4:, 1] = t[:, j]
            DT[:, :, 1, 4:] = DT[:, :, 4:, 1] = hess[j]
            put(3 + j, T, DT, -p * sn, -p * p * c)
            i = 3 * (9 + j)
            xi[:, i], xd[:, i], Dx[:, i] = c * t[:, j], -p * sn * t[:, j], c * hess[j]
            for m in (0, 1):
                Dx[:, i + 1 + m] = c * ein("na,nb->nab", t[:, m], t[:, j])
        T = np.zeros((N, 8, 8))
        T[:, 4:, 4:] = I4
        put(5, T, none, c, -p * sn)
        for ty, i, j in PAIR:
            A = ein("na,nb->nab", t[:, i], t[:, j])
            G = ein("nca,nb->ncab", hess[i], t[:, j]) + ein("ncb,na->ncab", hess[j], t[:, i])
            T, DT = np.zeros((N, 8, 8)), np.zeros((N, 4, 8, 8))
            T[:, 4:, 4:], DT[:, :, 4:, 4:] = (A + A.swapaxes(1, 2)) / 2, (G + G.swapaxes(2, 3)) / 2
            put(ty, T, DT, c, -p * sn)
        return k, D, xi, Dx, xd

    def local(s, p, first=False):
        """sqrt(-g)[R - H dphi dphi - 2U] to second (or first) order in local values and slopes, two phases summed"""
        N, t, xx, F, r, b0, O2 = len(s.X), s.t, s.x, s.Fv, s.r, s.b0, 0.
        f8 = np.zeros((N, 8))
        f8[:, 4:] = s.f
        M0 = np.zeros((N, 8, 8))
        M0[:, 4:, 4:] = 3 * I4 - s.H + 42 * ein("na,nb->nab", s.f, s.f)
        m0, U0 = ein("nAA->n", M0), r[4, 0]
        sl = lambda q: np.stack([r[q, 1], r[q, 2]], 1)
        h2 = lambda q: np.array([[r[q, 3], r[q, 4]], [r[q, 4], r[q, 5]]]).transpose(2, 0, 1)
        db = np.array([[[r[q, 1], r[q, 2]] for q in row] for row in ((1, 2), (2, 3))]).transpose(3, 0, 1, 2)
        hb = np.array([[h2(1), h2(2)], [h2(2), h2(3)]]).transpose(2, 0, 1, 3, 4)
        tt = ein("nia,nja->nij", t, t)
        full = lambda a: a[:, None, None]
        for ph in (0., math.pi / 2):
            k, D, xi, Dx, xd = s.fields(p, ph)
            up, tr = k * SG[:, None] * SG, ein("niAA,A->ni", k, SG)
            Dt, dv = ein("niCAA,A->niC", D, SG), ein("niAAB,A->niB", D, SG)
            # the four fields: H and U carried along to y + xi, first and second order
            X1, V1 = ein("nia,nja->nij", xi, t), ein("niab,njb->niaj", Dx, t) - ein("nia,nj->niaj", xi, xx)
            sy, n2 = Dx + Dx.swapaxes(2, 3), ein("nia,nja->nij", xi, xi)
            T1 = ein("nij,nj->ni", X1, sl(0))[:, :, None, None] * I4 + r[0, 0][:, None, None, None] * sy
            T1 = T1 + ein("nijl,nml,nia,njb->nmab", db, X1, t, t)
            q = ein("nij,nmai,njb->nmab", b0, V1, t)
            T1, U1 = T1 + q + q.swapaxes(2, 3), ein("nij,nj->ni", X1, sl(4))
            T2 = 4 * (-.5 * n2 * full(ein("ni,ni->n", sl(0), xx)) + .5 * ein("nmi,nij,nkj->nmk", X1, h2(0), X1))
            T2 = T2 + ein("nmi,ni,nkaa->nmk", X1, sl(0), sy)
            T2 = T2 + full(r[0, 0]) * (ein("niab,njab->nij", Dx, Dx) - (3 if "K7" not in MUT else 0) * n2)
            T2 = T2 - .5 * n2 * full(ein("nijl,nl,nij->n", db, xx, tt)) - n2 * full(ein("nij,nij->n", b0, tt))
            T2 = T2 + .5 * ein("nijlo,nml,nko,nij->nmk", hb, X1, X1, tt)
            T2 = T2 + 2 * ein("nijl,nml,nkai,nja->nmk", db, X1, V1, t)
            T2 = T2 + ein("nij,nmai,nkaj->nmk", b0, V1, V1) + ein("nia,nab,njb->nij", xd, s.H, xd)
            T2 = T2 - 2 * ein("nij,nmb,nkab,ni,nja->nmk", b0, xi, Dx, xx, t)
            U2 = -.5 * n2 * full(ein("ni,ni->n", sl(4), xx)) + .5 * ein("nmi,nij,nkj->nmk", X1, h2(4), X1)
            T8 = np.zeros((N, 33, 8, 8))
            T8[:, :, 4:, 4:] = T1
            T8[:, :, 1, 4:] = T8[:, :, 4:, 1] = ein("nab,nib->nia", s.H, xd)
            trT, km = ein("niaa->ni", T1), ein("niAB,nAB->ni", up, M0)
            if first:
                L = .5 * tr * m0[:, None] - km - trT - 2 / F[:, None] ** 2 * (.5 * tr * U0[:, None] + U1)
                return (L + 6 * ein("niC,nC->ni", dv - Dt, f8)) * s.w[:, None]
            tw = lambda a, b: ein("ni,nj->nij", a, b)
            qd = tw(tr, tr) / 8 - ein("niAB,njAB->nij", up, k) / 4
            o = ein("niAC,C,njCB,nAB->nij", up, SG, up, M0) - .5 * tw(tr, km) + qd * full(m0)
            o = o - .5 * tw(tr, trT) + ein("niAB,njAB->nij", up, T8) - T2
            o = o - 2 / full(F) ** 2 * (qd * full(U0) + .5 * tw(tr, U1) + U2)
            c = .5 * (np.einsum("niACB->niCAB", D) + np.einsum("niBCA->niCAB", D) - D) * SG[:, None, None]
            o = o + ein("niCAD,A,njDCA->nij", c, SG, c) - .5 * ein("niCAA,A,njC->nij", c, SG, Dt)
            v = .5 * ein("ni,njC,nC->nij", tr, dv - Dt, f8) - ein("niAB,njABC,nC->nij", up, D, f8)
            v = v + ein("niAB,njCAB,nC->nij", up, D, f8) + ein("niCD,njD,nC->nij", up, Dt - dv, f8)
            o = (o + 6 * v) * full(s.w)
            O2 = O2 + (o + o.swapaxes(1, 2)) / 2
        return O2

    def Q(s, p):
        M, N = s.local(p) * s.W[:, None, None], len(s.X) * 33
        return s.B.reshape(N, -1).T @ ein("nij,njb->nib", M, s.B).reshape(N, -1)

    def relabel(s, deg):
        """null vectors: zeta = F q t_j, all fields moved by zeta(y) cos(p x)"""
        F, out, pos = s.F, [], {c: i for i, c in enumerate(s.cols)}
        x = [{(1, 0): 1.}, {(0, 1): 1.}]
        g = [[{(0, 0): 1., (2, 0): -1.}, {(1, 1): -1.}], [{(1, 1): -1.}, {(0, 0): 1., (0, 2): -1.}]]
        for j in (0, 1):
            for m in monos(deg):
                f, v = mul(F, {m: 1.}), np.zeros(len(s.cols))

                def put(t, a, c):
                    for q, u in a.items():
                        if u:
                            v[pos[TYPES.index(t), q]] += c * u
                put("X%d" % (j + 1), f, 1)
                put("Y%d" % (j + 1), f, 1)
                for i in (0, 1):
                    for t in ("Nt", "Ns", "S0"):
                        put(t, mul(mul({m: 1.}, der(F, i)), g[i][j]), -2)
                    put("S%d" % (1 + i + j), der(f, i), 2)
                put("S0", mul(f, x[j]), -2)
                out.append(v)
        return np.array(out).T

    def load(s, chi=0., push=0., exch=1., flat=False, sig=.35):
        """1/2 T^AB (k - exch L_xi g)_AB; matter round the place (x1, z) = (sin chi, cos chi) or spread as F^-6;
        push = stress in each hidden direction over the energy density"""
        D = s.w if flat else np.exp(-(1 - math.sin(chi) * s.X - math.cos(chi) * s.Z) / sig ** 2)
        D, v = s.W * D / (s.W @ D), np.zeros((len(s.X), 33))
        tt, al = ein("nia,nja->nij", s.t, s.t), ein("nja,na->nj", s.t, s.f)
        v[:, 0], v[:, 15] = -.5, 2 * push
        for ty, i, j in PAIR:
            v[:, 3 * ty] = .5 * push * tt[:, i, j]
        for j in (0, 1):                               # -J.xi, with J = div T
            i = 3 * (9 + j)
            v[:, i] = exch * (-al[:, j] + push * (4 * s.x[:, j] + 4 * al[:, j]))
            for m in (0, 1):
                v[:, i + 1 + m] = -exch * push * tt[:, m, j]
        return ein("n,ni,nia->a", D, v, s.B)

    def answer(s, p, S):
        """Q u = S by singular values: u, and the part of S that no answer reaches"""
        d = np.ones(len(s.ty))
        d[s.ty == 2], d[(s.ty == 3) | (s.ty == 4)] = 1 / p ** 2, 1 / p
        l, v = np.linalg.eigh(s.Q(p) * d * d[:, None])
        r = (S.T * d).T
        c = v.T @ r
        k = np.abs(l) > 1e-11 * np.abs(l).max()
        miss = np.linalg.norm(c[~k], axis=0) / np.linalg.norm(c, axis=0)
        return ((v[:, k] @ (c[k].T / l[k]).T).T * d).T, miss

    def spin0(s, even=False):
        """m^2 K = P on shakings that keep gravity's rules (rows of Ns - 3 Nt and of Y)"""
        ok = [not even or (q[0] % 2 == 0) != (t in (3, 7, 9)) for t, q in s.cols]
        z = [i for i, (t, q) in enumerate(s.cols) if ok[i] and t in (0, 5, 6, 7, 8, 9, 10)]
        T = np.zeros((len(s.cols), len(z)))
        twin = {i: s.cols.index((1, q)) for i, (t, q) in enumerate(s.cols) if t == 0}
        for c, i in enumerate(z):
            T[i, c] = 1
            if i in twin:
                T[twin[i], c] = 1
        Q0, Q1 = s.Q(0.), s.Q(1.)
        C = np.vstack([Q1[[i for i, (t, q) in enumerate(s.cols) if ok[i] and t in (3, 4)]] @ T] + [
            (Q1[j] - 3 * Q1[i])[None] @ T for i, j in twin.items() if ok[i]])
        T = T @ la.null_space(C / np.linalg.norm(C, axis=1)[:, None], rcond=1e-9)
        K = -4 * T.T @ (Q1 - Q0) @ T
        m2, v = la.eigh(-4 * T.T @ Q0 @ T, K)
        return m2, T @ v, np.linalg.eigvalsh(K)[0]

    def spin2(s):
        i = np.flatnonzero(s.ty == 0)
        B, G, w = s.B[:, 0][:, i], ein("nlc,nla->nac", s.B[:, 1:3][:, :, i], s.t), s.W * s.w
        l, v = la.eigh(ein("n,nac,nad->cd", w, G, G), ein("n,nc,nd->cd", w, B, B))
        return l, v, i


_keep = {}


def ball(A=1., eps=.1, c1=1., n=7):
    key = A, eps, c1, n, frozenset(MUT & {"K1", "K6", "K7"})
    if key not in _keep:
        _keep[key] = Ball(warp(A, eps, c1), n, 12, 6. if not MUT & {"K1", "K6"} else 5.9)
    return _keep[key]


CHI = (0., .8, 1.6, 2.4)


def k1():
    b, c = ball(c1=.01), ball()
    one = max(np.abs(ein("n,nia,ni->a", s.W, s.B, s.local(0., True))).max() for s in (b, c))
    off = lambda s, q: np.abs(q @ s.relabel(4)).max() / np.abs(q).max()
    two = max(off(b, b.Q(0.)), off(b, b.Q(.7)), off(c, c.Q(.7)))
    return one < 1e-9 and two < 1e-8, "first-order equations off by %.0e, relabellings by %.0e" % (one, two)


def k2():
    b = ball(c1=.01)
    G, sg = b.relabel(4), 1. if "K2" not in MUT else -1.
    on = max(np.abs(b.load(c, q, sg) @ G).max() for c in CHI for q in (0., .25, -.5))
    off = [np.abs(b.load(c, 0., 0.) @ G).max() for c in CHI]
    return on < 1e-13 and min(off) > .01, "change of the load by relabelling: %.0e with the exchange; without: %s" % (
        on, ", ".join("%.3f" % q for q in off))


def loads(b, ex=1.):
    return np.array([b.load(c, 0., ex) for c in CHI]).T


def k3():
    b, ex = ball(), 1. if "K3" not in MUT else .5
    u, on = b.answer(.7, loads(b, ex))
    _, off = b.answer(.7, loads(b, 0.))
    g = -2 * b.V * loads(b, ex).T @ u
    ok = on.max() < 1e-9 and off.min() > .02 and np.abs(g - g.T).max() < 1e-9 * g.max()
    return ok, "part of the source with no answer, at depths 0, .8, 1.6, 2.4: %.0e with the exchange; without it %s" % (
        on.max(), ", ".join("%.3f" % q for q in off))


def tower(b):
    m2, v, k0 = b.spin0()
    l, a, i = b.spin2()
    S = loads(b)
    return m2, -2 * S.T @ v, l, -2 * S[i].T @ a, k0


def k4():
    b, c = ball(), 4 / 3 if "K4" not in MUT else 1.
    m2, L, l, a, k0 = tower(b)
    off, S = [], loads(b)
    for p in (.02, .7, 2.):
        g = -2 * b.V * S.T @ b.answer(p, S)[0]
        h = 1 / p ** 2 + c * b.V * (a[:, 1:] / (l[1:] + p * p)) @ a[:, 1:].T + 2 * b.V * (L / (m2 + p * p)) @ L.T
        off.append(np.abs(g / h - 1).max())
    return max(off) < 1e-4 and k0 > 0, "4 x 4 depths, p = .02, .7, 2: direct answer against the mode sum, off by " \
        "%.0e, %.0e, %.0e" % tuple(off)


def k5():
    b = ball()
    m2, L, l, a, _ = tower(b)
    f = lambda m, r: (1 + m * r) * np.exp(-m * r)
    R = lambda r: 1 + (4 / 3 * b.V * (a[:, 1:] * f(np.sqrt(l[1:]), r)) @ a[:, 1:].T
                       + 2 * b.V * (L * f(np.sqrt(np.abs(m2)), r)) @ L.T * ("K5" not in MUT))
    like, far = [R(r)[0, 0] for r in (1., 3., 10., 30., 60.)], [R(r)[0, 3] for r in (.1, 1., 3., 10., 30., 60.)]
    ok = abs(like[-1] - 1) < 1e-3 and like[2] > 1.25 and 0 < far[0] < .05 and far[1] < .7 and far[2] > 1.4
    ok = ok and np.abs(R(3.) - R(3.).T).max() < 1e-12
    return ok, "eps .1, A 1: same depth, r = 1, 3, 10, 30, 60: %s; depths 0 and 2.4, r = .1, 1, 3, 10, 30, 60: %s" % (
        ", ".join("%.3f" % q for q in like), ", ".join("%.3f" % q for q in far))


def k6():
    want = {(0., 1.): -.002618, (1., 1.): .026714, (0., .01): -.003429, (1., .01): .023776}
    out, ok = [], True
    for (A, c1), w in want.items():
        lo = [ball(A, .1, c1, n).spin0(True) for n in (5, 7)]
        got = [q[0][0] for q in lo]
        ok &= abs(got[1] - w) < 2e-6 and abs(got[1] - got[0]) < 3e-6 and lo[1][0][1] > 3.9
        ok &= lo[1][2] > 0
        out.append("%g %g: %.6f (next %.2f)" % (A, c1, got[1], lo[1][0][1]))
    return ok, "A, c1: m^2 at eps .1: " + "; ".join(out)


def k7():
    b = ball(1., 0.)
    i = np.isin(b.ty, (9, 10))
    Q0, Q1 = b.Q(0.)[np.ix_(i, i)], b.Q(1.)[np.ix_(i, i)]
    l, v = np.linalg.eigh(Q0 - Q1)
    T = v[:, l > 1e-9 * l[-1]] / np.sqrt(l[l > 1e-9 * l[-1]])
    e = np.linalg.eigvalsh(-T.T @ Q0 @ T)[:4]
    low = [np.linalg.eigvalsh(ball(A, .1, c).H).min() for A, c in ((0., 1.), (1., 1.), (0., .01), (1., .01))]
    ok = np.abs(e - [-2, -2, 0, 4]).max() < 1e-6 and min(low) > 2
    return ok, "map alone, no warp: %s; least eigenvalue of 3h + 6 Hess F/F at eps .1: %.2f" % (
        ", ".join("%.3f" % (q + 0.) for q in e), min(low))


def k8():
    r, y, th, e = sp.symbols("r y theta e", positive=True)
    N, A, R, C, D, m, rho, p = [sp.Function(n)(r, y) for n in ("N", "A", "R", "C", "D", "m", "rho", "p")]
    # sheet: t, r, theta, varphi; hidden: y with a mixed part m, and three more of size D
    g = sp.diag(-N ** 2, A ** 2, R ** 2, R ** 2 * sp.sin(th) ** 2, C ** 2, D ** 2, D ** 2, D ** 2)
    g[1, 4] = g[4, 1] = m
    x = [sp.Symbol("t"), r, th, sp.Symbol("f"), y] + list(sp.symbols("q1:4"))
    # matter along the sheet only; the mutant gives it a hidden push too
    T = sp.diag(rho / N ** 2, p / A ** 2, p / R ** 2, p / R ** 2 / sp.sin(th) ** 2, 0, 0, 0, 0)
    T[5, 5] = 0 if "K8" not in MUT else p / D ** 2
    root = N * R ** 2 * sp.sin(th) * D ** 3 * sp.sqrt(A ** 2 * C ** 2 - m ** 2)
    mix = T * g
    J = lambda b: sum(sp.diff(root * mix[a, b], x[a]) for a in range(8)) / root - sum(
        sp.diff(g[a, c], x[b]) * T[a, c] for a in range(8) for c in range(8)) / 2
    V = root / (N * A * R ** 2 * sp.sin(th))           # hidden room per sheet
    law = (sp.diff(N * V * p, r) + rho * V * sp.diff(N, r)) / (N * V)
    exact = sp.simplify(J(1) - law) == 0
    theirs = sp.simplify(J(1) - (sp.diff(N * p, r) + rho * sp.diff(N, r)) / N - p * sp.diff(sp.log(V), r)) == 0
    # sheets phi = y + e xi(r, y) = const in a warp F(y): lapse slope along the sheet against that at fixed y
    F, n, xi, y0 = sp.Function("F"), sp.Function("n"), sp.Function("xi"), sp.Symbol("y0")
    ln = lambda Y: -sp.log(F(Y)) + e * n(r, Y) / 2
    along = sp.diff(ln(y0 - e * xi(r, y0)), r)
    gap = sp.diff(along, e).subs(e, 0).doit() - sp.diff(n(r, y0), r) / 2
    shift = sp.simplify(gap - sp.diff(xi(r, y0), r) * sp.diff(F(y0), y0) / F(y0)) == 0
    return exact and theirs and shift, "(N V p)' = -rho V N' on phi = const (V: hidden room per sheet): %s; (N p)' = " \
        "-rho N' drops p (ln V)': %s; at fixed y the slope of ln N misses xi'.dlnF: %s" % (exact, theirs, shift)


def k9():
    D4, b, F, y, c = sp.symbols("D4 b F y c")
    n = 4
    need = sp.solve(b - (-D4 + n * b) / (n + 2), b)[0]
    W = sp.Function("F")(y)                            # T^m_n and T^a_b go as F^2; J along y
    q = c * W ** 2 * need / D4
    J = W ** 8 * sp.diff(W ** -8 * q, y) + sp.diff(sp.log(W), y) * (-c * W ** 2 + n * q)
    ok = sp.simplify(need + D4 / 2) == 0 and sp.simplify(J) == 0
    s, rows = ball(), []
    hold = -.5 if "K9" not in MUT else -.4
    for p in (.02, .1634, 1.):
        for push in (0., .25, hold):
            probe = s.load(0., flat=True)
            space = np.zeros_like(probe)
            space[s.ty == 1], space[s.ty >= 9] = probe[s.ty == 0], probe[s.ty >= 9]
            u, miss = s.answer(p, s.load(0., push, flat=True))
            rows.append((-(space @ u) / (probe @ u), -2 * s.V * (probe @ u) * p * p, miss))
    r = np.array(rows).reshape(3, 3, 3)
    ok = ok and np.abs(r[:, 2, :2] - 1).max() < 1e-7 and r[0, :2, 0].min() > .96 and abs(r[2, 0, 0] - .211) < .01
    ok = ok and abs(r[2, 1, 0]) < .02 and r[:, :, 2].max() < 1e-9
    return ok, "b = -D4/2 each, J = 0; gamma at p = .02, .163, 1 (size mode .163): b = 0: %.3f %.3f %.3f; b = rho/4: " \
        "%.3f %.3f %.3f; b = -rho/2: %.6f %.6f %.6f" % tuple(r[:, :, 0].T.ravel())


def k10():
    from scipy.optimize import linprog
    nec = 1. if "K10" not in MUT else .5

    def top(n, share, P=0.):
        """most rho_kin at rho = 1: unknown rho_kin and the rest's stress q_a >= -nec rho_rest; visible pressure P"""
        Aeq = np.hstack([np.array(share, float)[:, None], np.eye(n)])
        Aub = np.hstack([np.full((n, 1), nec) * 1., -np.eye(n)])
        s = linprog(np.r_[-1., np.zeros(n)], A_ub=Aub, b_ub=np.full(n, nec), A_eq=Aeq, b_eq=np.full(n, -(1 - P) / 2),
                    bounds=[(0, 1)] + [(None, None)] * n)
        return s.x[0]
    v = [top(4, [.25] * 4), top(4, [1, 0, 0, 0]), top(4, [.5, .5, 0, 0]), top(4, [.25] * 4, .5), top(2, [.5] * 2)]
    ok = np.abs(np.array(v) - [2 / 5, 1 / 4, 1 / 3, 3 / 5, 1 / 3]).max() < 1e-9
    r = sp.symbols("r", positive=True)                 # a held round lump in four flat directions
    pr = sp.exp(-r ** 2) * (1 + r ** 2)
    pt = pr + r * sp.diff(pr, r) / 3
    zero = sp.integrate((pr + 3 * pt) * r ** 3, (r, 0, sp.oo))
    return ok and zero == 0, "most rho_kin/rho: %.3f even, %.3f one way, %.3f two ways, %.3f for sum p_visible = .5; " \
        "two hidden directions %.3f; hidden stress of a held lump sums to %s" % (*v, zero)


def k11():
    pw = -6. if "K11" not in MUT else -5.5
    x, w = np.polynomial.legendre.leggauss(28)
    x, w = (x + 1) / 2, w / 2

    def crossing(d, k):
        """V and W for Om = 1 + sum [sqrt(u_i^2 + d^2(1 + u^2)) - d]/[sqrt(1 + d^2) + 3d], u = k y; W over unit y"""
        c = 1 / (math.sqrt(1 + d * d) + 3 * d)
        V = W = 0.
        for j in range(4):                             # cone over each face of the cube u_j = largest
            q = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)
            g = 16 * np.einsum("i,j,k->ijk", w, w, w).ravel()
            u = np.insert(q, j, 1., axis=1)
            n2, lead = (u * u).sum(1), c * sum(np.sqrt(u[:, i] ** 2 + d * d * (u * u).sum(1)) for i in range(4))
            s, ds = x / (1 - x), w / (1 - x) ** 2
            for a, da in zip(s, ds):
                om = 1 + c * sum(np.sqrt((a * u[:, i]) ** 2 + d * d * (1 + a * a * n2)) - d for i in range(4))
                V += g @ om ** pw * a ** 3 * da
            W += g @ (lead ** pw * ((u / k) ** 2).sum(1))
        return V / np.prod(k), W / np.prod(k)
    V, W = crossing(.25, np.array([.1, 1, 1, 1]))
    thin = [crossing(0., np.array(k)) for k in ([1., 1, 1, 1], [.5, 1, 1, 1])]
    ok = abs(V / 10 - 1.472141) < 1e-4 and abs(W / V - 149.08) < .1
    ok = ok and all(abs(b / a / t - 1) < 2e-3 for (a, b), t in zip(thin, (8., 14.)))
    # round valley Om^2 = 1 + r^2: V = pi^2/2, W = 2 pi^2; shells at r = 0, 1, 3, slope of G in ln(1/p) = W/(4 V^2)
    M, S = 1500, []
    r = .02 * np.sinh(np.linspace(0, math.asinh(4000 / .02), M + 1))
    m, h = (r[1:] + r[:-1]) / 2, np.diff(r)
    we = 2 * math.pi ** 2 * m ** 3 * (1 + m * m) ** (pw / 2) * h
    f = 2 * math.pi ** 2 * r[1:-1] ** 3 * (1 + r[1:-1] ** 2) ** (pw / 2) / np.diff(m)
    src = np.array([np.exp(-(m - c) ** 2 / .02) * we for c in (0., 1., 3.)])
    src /= src.sum(1)[:, None]
    for p in (.012, .006):
        dg = np.r_[f, 0] + np.r_[0, f] + p * p * we
        S.append(src @ la.solveh_banded(np.array([np.r_[0, -f], dg]), src.T) - 1 / we.sum() / p ** 2)
    k = (S[1] - S[0]) / math.log(2) * math.pi ** 2 / 2
    ok = ok and np.abs(k - 1).max() < 1.2e-2 and np.abs(S[0] - S[0].T).max() < 1e-6
    return ok, "crossing: V/(ell a^3) = %.4f, W/V = %.2f a^2; thin 2(ell^2 + 3a^2): %.3f for 8, %.3f for 14; tail " \
        "over W/V for shells at 0, 1, 3 in a round valley: %.4f to %.4f" % (
            V / 10, W / V, thin[0][1] / thin[0][0], thin[1][1] / thin[1][0], k.min(), k.max())


CHECKS = [("K%d" % (i + 1), f) for i, f in enumerate((k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11))]


def main():
    mutants = "--mutants" in sys.argv
    if not mutants and "--selftest" not in sys.argv:
        print(__doc__)
        return 0
    good = 0
    for n, f in CHECKS:
        MUT.clear()
        if mutants:
            MUT.add(n)
        ok, txt = f()
        good += bool(ok) != mutants
        print("%-3s %s" % (n, ("NOT caught" if ok else "caught") if mutants else ("ok    " if ok else "FAIL  ") + txt),
              flush=True)
    print("%d of %d %s" % (good, len(CHECKS), "mutants caught" if mutants else "checks"))
    return int(good != len(CHECKS))


if __name__ == "__main__":
    sys.exit(main())
