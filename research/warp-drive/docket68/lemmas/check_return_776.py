#!/usr/bin/env python3
"""check_return_776.py -- second reader of RETURN-776 (light's own mode in a street whose lines run back outside).

Own code from the laws; nothing of return_776.py is imported.  Units: hbar = c = 1, r_h = 1, light's colour 1.03; lines
in units of the most 676's law lets a field count for; weights in E of the README, both sheets.  Light e^{i(kz - wt)}.
READ: l, r_h, the gap 3.8 (the record).  Assumed: currents that light passes; wires too heavy for it to shake; "shorted"
means no electric side at all along the lines (good to 1 part in 1e4 or better, C1); the rest answers by 676's law.
Method where charges short light: its electric side is f grad(Y) + z-part, Y the count of lines, so nothing lies along a
line by the way it is written.  Closed lines on which charge waves keep step with the light eat it.  The label of the
lines goes on a bent path past them (C4, C5, C10), or the waves are smeared a little and the smear is taken to nought.

  C1  one electron loop: the answer along the lines grows as the field; above the gap it is -(2 alpha e B/pi)/w^2
  C2  676's law alone, staggered cells, tie from the ten-part stress: the page's 1.01177 and 23.8 l
  C3  charges in, the street as drawn: no shape of light in the core is held
  C4  sharp rim, radius 10 and 20: 83 and some 700 clocks, on cells that follow the lines
  C5  a soft wide rim holds: the loss falls e-fold for each 2.2 r_h; two methods
  C6  what the round street then weighs: hundreds of E, not millions
  C7  ring street: n, length, weight; with currents in the walls alone the field isn't 1/r
  C8  a ring with its currents spread weighs 69 E, not 81
  C9  the ring's holder: as heavy as its lines only with braces through the light; two bare walls 2.3 times
  C10 a ring out of round: 8 waves round it cost light at e^2, 4 waves at e^4, 3 or fewer next to nothing
  C11 what the ring's walls may take from the light, and when the inner wall is steady
  C12 lines along the way against the push: how much holder they save
  C13 lines along the way as the walls themselves: they short the wave's part along the way (one code, no reader)

  python3 check_return_776.py --selftest | --mutants
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np                                                               # noqa: E402
import scipy.linalg as la                                                        # noqa: E402
import scipy.sparse as sp                                                        # noqa: E402
import scipy.sparse.linalg as sla                                                # noqa: E402
from numpy.polynomial.legendre import Legendre, leggauss, legvander              # noqa: E402
from scipy.integrate import quad                                                 # noqa: E402
from scipy.interpolate import BSpline                                            # noqa: E402
from scipy.optimize import brentq, linprog                                       # noqa: E402
from scipy.special import jv                                                     # noqa: E402

MUT = {}
W0, GAP, AL = 1.03, 3.8, 1 / 137.035999
PER = 2 * 3 / (8 * math.pi) / (3 * math.pi / 8)                                  # weight an l of both sheets, in E
ELL, RH = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)                              # metres (READ, the record)
FAR = [x / y for x, y in zip(ELL, RH)]                                           # l in r_h


def lag(p, x):
    xn = np.r_[-1, np.sort(Legendre.basis(p).deriv().roots().real), 1]
    V = np.linalg.inv(legvander(xn, p))
    dP = np.stack([Legendre.basis(j).deriv()(x) if j else 0 * x for j in range(p + 1)], 1)
    return legvander(x, p) @ V, dP @ V


class Heap:
    """sparse matrix gathered from blocks"""
    def __init__(s):
        s.p = []

    def add(s, i, j, M):
        a, b = np.meshgrid(i, j, indexing="ij")
        s.p.append((a.ravel(), b.ravel(), M.ravel()))

    def out(s, n, keep):
        i, j, v = [np.concatenate([x[c] for x in s.p]) for c in range(3)]
        return sp.csc_matrix((v, (i, j)), shape=(n, n))[keep][:, keep]


def near(A, N, k0, nev=2, vec=False):
    """A x = k^2 N x near k0"""
    lu = sla.splu((A - k0 * k0 * N).tocsc())
    op = sla.LinearOperator(A.shape, matvec=lambda v: lu.solve(N @ v), dtype=complex)
    mu, U = sla.eigs(op, k=nev, which="LM", tol=1e-13, v0=np.ones(A.shape[0], complex))
    k = np.sqrt(k0 * k0 + 1 / mu)
    k = np.where(k.real < 0, -k, k)
    o = np.argsort(-k.real)
    return (k[o], U[:, o]) if vec else k[o]


def guess(b, part=0.8):
    return W0 * (1 + part * (math.sqrt(1 + b * b) - 1))


# ------------------------------------------------- shorted light where the lines are the circles of two foci
class Round:
    """Y'(t) = (a/2) sech^mu t on circles t = const.  mu = 2: Y = y/(1 + r^2/a^2), a soft round core of radius a"""
    def __init__(s, a, b, mu=2.0, Ns=16, ne=16, p=6, tmax=6.0, bend=0.2):
        s.a, s.b, s.mu, s.Ns, s.ne, s.p = a, b, mu, Ns, ne, p
        ns = 3 * Ns
        s.th, n = (np.arange(ns) + 0.5) * np.pi / ns, np.arange(Ns)
        s.C, S, s.ws = np.cos(np.outer(s.th, n)), -n * np.sin(np.outer(s.th, n)), np.pi / ns * 4
        s.ed = np.linspace(0, tmax, ne + 1)
        s.xq, s.wq = leggauss(p + 3)
        L, dL = lag(p, s.xq)
        s.Ld = legvander(s.xq, p - 1)
        nf, ha, hn = ne * p * Ns, Heap(), Heap()
        for e in range(ne):
            hh, t = s.cell(e)
            tau, tp = t - 1j * bend * np.tanh(t), 1 - 1j * bend / np.cosh(t) ** 2
            D = np.cosh(tau)[:, None] - np.cos(s.th)
            u = 1 + (b * 0.5 * np.cosh(tau)[:, None] ** (-mu) * D) ** 2
            blocks(s.C, S, L, dL, s.Ld, (s.wq * hh * tp)[:, None] * s.ws, hh * tp, a * a / D ** 2, u, ha, hn,
                   e * p * Ns, nf + e * p * Ns)
        N = nf + (ne * p + 1) * Ns
        keep = np.r_[np.arange(nf), np.arange(nf + Ns, N)]
        s.A, s.N = ha.out(N, keep), hn.out(N, keep)

    def cell(s, e):
        hh, c = (s.ed[e + 1] - s.ed[e]) / 2, (s.ed[e + 1] + s.ed[e]) / 2
        return hh, c + hh * s.xq

    def solve(s, k0=None):
        k, U = near(s.A, s.N, k0 or guess(s.b), 3, vec=True)
        wide = []                                                                # of these, the shape most in the middle
        for i in range(len(k)):
            s.v = U[:, i]
            x, y, W, psi, _u = s.points()
            p2 = abs(psi) ** 2 * W
            wide.append((p2 * (x * x + y * y)).sum() / p2.sum())
        i = int(np.argmin(wide))
        s.k, s.v = k[i], U[:, i]
        return s.k

    def points(s):
        out = []
        for e in range(s.ne):
            hh, t = s.cell(e)
            f = s.Ld @ s.v[e * s.p * s.Ns:(e + 1) * s.p * s.Ns].reshape(s.p, s.Ns) @ s.C.T
            D = np.cosh(t)[:, None] - np.cos(s.th)
            h = s.a / D
            out.append((np.sin(s.th) * h, np.sinh(t)[:, None] * h, h * h * (s.wq * hh)[:, None] * s.ws, f / h,
                        1 + (s.b * 0.5 * np.cosh(t)[:, None] ** (-s.mu) * D) ** 2))
        return [np.concatenate([o[i].ravel() for o in out]) for i in range(5)]

    def lines(s):
        t, wt = leggauss(80)
        t, wt, th = (t + 1) * 5, wt * 5, (np.arange(200) + 0.5) * np.pi / 200
        D = np.cosh(t)[:, None] - np.cos(th)
        u = 1 + (s.b * 0.5 * np.cosh(t)[:, None] ** (-s.mu) * D) ** 2
        return 4 * ((np.sqrt(u) - 1) * (s.a / D) ** 2 * wt[:, None]).sum() * np.pi / 200


def blocks(C, S, L, dL, Ld, W, dt, h2, u, ha, hn, f0, g0):
    """w^2 e f^2 - e f_s^2/h^2 against k^2 [m (g_t - f)^2 + e g_s^2 - w^2 e h^2 g^2], e = u^-1/2, m = u^-3/2"""
    e1, m3 = u ** -0.5, u ** -1.5
    if MUT.get("C5"):
        m3 = e1                                                                  # lines that don't slow light
    cc = lambda P, v, Q, q: (P.T * (v[q] * W[q])) @ Q                            # noqa: E731
    A = F = X = G = 0
    for q in range(len(Ld)):
        v, g, dg = Ld[q], L[q], dL[q] / dt[q]
        M3 = cc(C, m3, C, q)
        A = A + np.kron(np.outer(v, v), W0 ** 2 * cc(C, e1, C, q) - cc(S, e1 / h2, S, q))
        F, X = F + np.kron(np.outer(v, v), M3), X - np.kron(np.outer(v, dg), M3)
        G = G + np.kron(np.outer(dg, dg), M3)
        G = G + np.kron(np.outer(g, g), cc(S, e1, S, q) - W0 ** 2 * cc(C, e1 * h2, C, q))
    fi, gi = f0 + np.arange(len(A)), g0 + np.arange(len(G))
    ha.add(fi, fi, A)
    for i, j, M in ((fi, fi, F), (fi, gi, X), (gi, fi, X.T), (gi, gi, G)):
        hn.add(i, j, M)


def tie_plain(x, y, W, psi, u, k):
    """a whole passage in l, wide light: light across the lines, stress b psi sqrt((1 + u + u^2)/u^1.5)"""
    psi = (psi * np.exp(-0.5j * np.angle((psi ** 2 * W).sum()))).real
    P = min(4.0, 24 / math.sqrt((psi ** 2 * W * (x * x + y * y)).sum() / (psi ** 2 * W).sum()))
    S, tot = np.sqrt(u - 1) * np.sqrt((u * u + u + 1) / u ** 1.5) * psi * W, 0
    xg, wg = leggauss(40)
    for p, w in zip((xg + 1) / 2 * P, wg * P / 2):
        for f in (np.arange(8) + 0.5) * np.pi / 16:
            Q = math.sqrt(p * p + k * k - W0 ** 2)
            F = (np.cos(p * math.cos(f) * x) * np.cos(p * math.sin(f) * y) * S).sum()
            tot += w * p * np.pi / 4 / (2 * np.pi) ** 2 * F * F * math.exp(-Q * GAP) / (2 * Q)
    return math.pi * (psi ** 2 * W).sum() / (2 * k * tot)


# ------------------------------------------------- shorted light on plain x, y splines, any soft shape
def spline(R, n, h0, odd, p=3):
    s = brentq(lambda s: R * math.sinh(s / n) / math.sinh(s) - h0, 1e-6, 30)
    br = R * np.sinh(s * np.arange(n + 1) / n) / np.sinh(s)
    br[-1] = R
    t = np.r_[[0] * p, br, [R] * p]
    xq, wq = leggauss(4)
    h, c = np.diff(br) / 2, (br[1:] + br[:-1]) / 2
    x, w = (c[:, None] + h[:, None] * xq).ravel(), (h[:, None] * wq).ravel()
    V = BSpline.design_matrix(x, t, p).tocsr()
    nb = V.shape[1]
    D = sp.csr_matrix(BSpline(t, np.eye(nb), p).derivative()(x))
    T = sp.eye(nb).tolil()
    if not odd:
        T[0, 1] = 1
    T = T.tocsr()[:, 1:nb - 1]
    return x, w, (V @ T).tocsr(), (D @ T).tocsr()


def smeared(a, m, b, nu, n, h0, Rf=4.0, nev=2, k0=None):
    """Y = y (1 + (r/a)^2m)^(-1/m): the larger m the sharper the rim.  nu smears f across the lines"""
    R = Rf * a
    x, wx, E, dE = spline(R, n, h0, False)
    _x, _w, O, dO = spline(R, n, h0, True)
    X, Y = np.repeat(x, len(x)), np.tile(x, len(x))
    W, r2 = 4 * np.repeat(wx, len(x)) * np.tile(wx, len(x)), (X * X + Y * Y) / a ** 2
    lg = np.logaddexp(0, m * np.log(r2))
    g, dg = np.exp(-lg / m), -np.exp(-lg * (1 / m + 1) + (m - 1) * np.log(r2))
    Yx, Yy = Y * dg * 2 * X / a ** 2, g + Y * dg * 2 * Y / a ** 2
    g2, r, d = Yx ** 2 + Yy ** 2, a * np.sqrt(r2), sp.diags
    gn, u = np.sqrt(g2), 1 + b * b * g2
    F0, sc = sp.kron(E, E, "csr"), 1 + r2
    F = d(sc) @ F0
    Fx = d(sc) @ sp.kron(dE, E, "csr") + d(2 * X / a ** 2) @ F0
    Fy = d(sc) @ sp.kron(E, dE, "csr") + d(2 * Y / a ** 2) @ F0
    Gg, Gx, Gy = sp.kron(E, O, "csr"), sp.kron(dE, O, "csr"), sp.kron(E, dO, "csr")
    q = lambda P, w, Q: P.T @ d(w * W) @ Q                                       # noqa: E731
    Bz, Fn = d(Yy) @ Fx - d(Yx) @ Fy, d(Yx / gn) @ Fx + d(Yy / gn) @ Fy
    Gn, Gs, Pf = d(Yx / gn) @ Gx + d(Yy / gn) @ Gy, d(Yy / gn) @ Gx - d(Yx / gn) @ Gy, d(gn) @ F
    lo = u ** -0.5 * (1 + 0.5j * np.clip((r / a - Rf / 2) / (Rf / 2), 0, 1) ** 2)  # far out light is let go
    m3 = u ** (-0.5 if MUT.get("C3") else -1.5)
    A = W0 ** 2 * q(F, lo * g2, F) - q(Bz, u ** -0.5, Bz) + 1j * W0 * nu * q(Fn, g2, Fn)
    Z = q(Pf, m3, Gn)
    N = sp.bmat([[q(Pf, m3, Pf), -Z], [-Z.T, q(Gn, m3, Gn) + q(Gs, u ** -0.5, Gs) - W0 ** 2 * q(Gg, lo, Gg)]])
    A = sp.bmat([[A, None], [None, sp.csr_matrix((Gg.shape[1],) * 2)]])
    k, U = near(A.tocsc(), N.tocsc(), k0 or guess(b, 0.75), nev, True)
    p2 = [abs(gn * (F @ U[:F.shape[1], i])) ** 2 * W for i in range(nev)]
    return [(z.real / W0, z.imag, v[r < 1.2 * a].sum() / v.sum()) for z, v in zip(k, p2)]


# ------------------------------------------------- shorted light in a sharp round street, cells along the lines
def sharp(a, b, nph=7, p=5, bend=0.15):
    """inside chords y = const; outside the same chords of the plane turned inside out, glued at the rim"""
    xq, wq = leggauss(p + 3)
    L, dL = lag(p, xq)
    Ld = legvander(xq, p - 1)
    se = np.r_[np.linspace(0, 1, 4), 1.4, 1.65, 1.82, 1.92, 2.0]
    pe = np.pi / 2 * np.r_[0, 0.02, 0.05, np.linspace(0.1, 1, nph)]
    S, ne = (len(se) - 1) * p + 1, len(pe) - 1
    nf, ha, hn = ne * p * S, Heap(), Heap()
    for e in range(ne):
        hp = (pe[e + 1] - pe[e]) / 2
        ph = (pe[e + 1] + pe[e]) / 2 + hp * xq
        phi, dp = ph - 1j * bend * np.sin(2 * ph), 1 - 2j * bend * np.cos(2 * ph)
        for q in range(len(se) - 1):
            hs, c = (se[q + 1] - se[q]) / 2, (se[q + 1] + se[q]) / 2
            out, s = c > 1, c + hs * xq
            s, sg = (2 - s, -1.0) if out else (s, 1.0)
            Ph, Ss = np.meshgrid(phi, s, indexing="ij")
            X = a * np.cos(Ph)
            h2 = ((a * a / ((Ss * X) ** 2 + (a * np.sin(Ph)) ** 2)) ** 2 if out else 1 + 0 * X).ravel()
            u = 1 + b * b / h2 * (0 if MUT.get("C4") and out else 1)
            W = (4 * wq[:, None] * hp * dp[:, None] * wq * hs * X * X).ravel()
            Vf, dfs = np.kron(Ld, L), np.kron(Ld, dL / hs) * sg
            Vg, dgs = np.kron(L, L), np.kron(L, dL / hs) * sg
            iX, tn = (1 / X).ravel()[:, None], (np.tan(Ph) * Ss).ravel()[:, None]
            gy = (np.kron(dL / hp, L) / np.repeat(dp, len(xq))[:, None] + tn * dgs) * iX
            fx, gx, e1, m3 = dfs * iX, dgs * iX, u ** -0.5, u ** -1.5
            cc = lambda P, v, Q: (P.T * (v * W)) @ Q                             # noqa: E731
            no = np.arange(e * p, e * p + p + 1)[:, None] * S + np.arange(q * p, q * p + p + 1)
            fi, gi, Z = no[:p].ravel(), nf + no.ravel(), -cc(Vf, m3, gy)
            ha.add(fi, fi, W0 ** 2 * cc(Vf, e1, Vf) - cc(fx, e1 / h2, fx))
            for i, j, M in ((fi, fi, cc(Vf, m3, Vf)), (fi, gi, Z), (gi, fi, Z.T),
                            (gi, gi, cc(gy, m3, gy) + cc(gx, e1, gx) - W0 ** 2 * cc(Vg, e1 * h2, Vg))):
                hn.add(i, j, M)
    N = nf + (ne * p + 1) * S
    keep = np.r_[np.arange(nf), np.arange(nf + S, N)]
    return near(ha.out(N, keep), hn.out(N, keep), guess(b, 0.7))[0]


# ------------------------------------------------- 676's law alone: staggered cells in (r, angle)
def yee(a, b, n):
    h, w = a / n, W0
    rn, d = list(np.arange(n + 1) * h), h
    while rn[-1] < 130:
        d *= 1.06 ** (24 / n)
        rn.append(rn[-1] + d)
    rn = np.array(rn)
    N, dr, dt = len(rn) - 1, np.diff(rn), np.pi / 2 / n
    rc, tn, tc = (rn[1:] + rn[:-1]) / 2, np.arange(1, n + 1) * dt, (np.arange(n) + 0.5) * dt

    def fld(r, t):
        i = r < a
        s = np.where(i, 1.0, (a / r) ** 2 * (0 if MUT.get("C2") else 1))
        return b * s * np.cos(t), np.where(i, -b, b * s) * np.sin(t), 1 + (b * s) ** 2
    I = sp.identity(n)
    Dt = sp.diags([np.ones(n), -np.ones(n - 1)], [0, -1])                        # angle: from tn to tc, nought at 0
    up = sp.diags([np.ones(N - 1), -np.ones(N - 1)], [0, -1], shape=(N, N - 1))  # radius: from rn (inner) to rc
    d_, k_ = sp.diags, lambda P, Q: sp.kron(P, Q, "csr")                         # noqa: E731
    nr, nt = N * n, (N - 1) * n
    z = lambda i, j: sp.csr_matrix((i, j))                                       # noqa: E731
    Cz = sp.hstack([k_(d_(-1 / (rc * dt)), Dt), k_(d_(1 / (rc * dr)) @ up @ d_(rn[1:-1]), I), z(nr, nt)]).tocsr()
    R0 = sp.hstack([z(nt, nr + nt), k_(d_(1 / (rn[1:-1] * dt)), Dt)]).tocsr()
    R1 = sp.hstack([z(nt, nr), -sp.identity(nt), z(nt, nt)]).tocsr()
    T0 = sp.hstack([z(nr, nr + nt), k_(-d_(1 / dr) @ up, I)]).tocsr()
    T1 = sp.hstack([sp.identity(nr), z(nr, 2 * nt)]).tocsr()
    at = lambda r, t, f: f(*fld(*np.meshgrid(r, t, indexing="ij")))              # noqa: E731
    lo, hi = dr[:-1] / 2 * (rn[1:-1] - dr[:-1] / 4), dr[1:] / 2 * (rn[1:-1] + dr[1:] / 4)
    ri = rn[1:-1]
    both = lambda t, f: at(ri - 1e-9, t, f) * lo[:, None] + at(ri + 1e-9, t, f) * hi[:, None]  # noqa: E731
    ep, wt = lambda x, y, u: u ** -0.5, np.r_[np.ones(n - 1), 0.5] * dt          # noqa: E731
    Wc, Wn = np.outer(rc * dr, np.full(n, dt)), np.outer(rc * dr, wt)
    Mz = d_((at(rc, tc, ep) * Wc).ravel())
    Mt = d_((at(rc, tn, lambda x, y, u: (1 - y * y / u) * u ** -0.5) * Wn).ravel())
    Mr = d_((both(tc, lambda x, y, u: (1 - x * x / u) * u ** -0.5) * dt).ravel())
    M = d_(np.r_[(at(rc, tn, ep) * Wn).ravel(), (both(tc, ep) * dt).ravel(), (both(tn, ep) * wt).ravel()])
    i, j = [q.ravel() for q in np.meshgrid(np.arange(1, N), np.arange(n), indexing="ij")]
    I_, J_, V_ = [], [], []
    for s in (0, 1):
        for q in (0, 1):
            ip, jp = i - 1 + s, j + q
            ok = jp >= 1
            r_ = rn[i] + (dr[ip] / 4 if s else -dr[ip] / 4)
            x, y, u = fld(r_, tc[j] + (dt / 4 if q else -dt / 4))
            I_.append(((i - 1) * n + j)[ok])
            J_.append((ip * n + jp - 1)[ok])
            V_.append((-x * y * u ** -1.5 * r_ * dr[ip] * dt / 4)[ok])
    Mx = sp.csr_matrix((np.concatenate(V_), (np.concatenate(I_), np.concatenate(J_))), shape=(nt, nr))
    sy = lambda Q: Q + Q.T                                                       # noqa: E731
    K0 = Cz.T @ Mz @ Cz + R0.T @ Mr @ R0 + T0.T @ Mt @ T0 + sy(R0.T @ Mx @ T0)
    K1 = sy(R0.T @ Mr @ R1 + T0.T @ Mt @ T1 + R0.T @ Mx @ T1 + T0.T @ Mx.T @ R1)
    K2 = R1.T @ Mr @ R1 + T1.T @ Mt @ T1 + sy(R1.T @ Mx @ T1)
    k = guess(b, 0.28)
    q0 = w * math.sqrt(2 * (k / w - 1))
    x = [np.outer(np.exp(-q0 * v), f).ravel() for v, f in ((rc, np.sin(tn)), (ri, np.cos(tc)))]
    x = np.r_[x[0], x[1], np.zeros(nt)]
    for _ in range(20):
        K = (K0 + k * K1 + k * k * K2).tocsc()
        lu = sla.splu((K - w * w * M).tocsc())
        for _q in range(4):
            y = lu.solve(M @ x)
            x = y / math.sqrt(y @ (M @ y))
        dk = (w * w - x @ (K @ x)) / (x @ ((K1 + 2 * k * K2) @ x))
        k += dk
        if abs(dk) < 1e-12:
            break
    tcm = lambda q: (np.c_[np.zeros(len(q)), q[:, :-1]] + q) / 2                 # noqa: E731
    rcm = lambda q: (lambda e: (e[1:] + e[:-1]) / 2)(np.vstack([q[:1], q, 0 * q[:1]]))  # noqa: E731
    er, et = tcm(x[:nr].reshape(N, n)), rcm(x[nr:nr + nt].reshape(N - 1, n))
    br, bz = rcm(((R0 + k * R1) @ x).reshape(N - 1, n)) / w, (Cz @ x).reshape(N, n) / w
    bt = ((T0 + k * T1) @ x).reshape(N, n) / w
    bt = (np.c_[bt[:, :1], bt[:, :-1]] + bt) / 2
    return k, stress_tie(k, *np.meshgrid(rc, tc, indexing="ij"), 4 * Wc, fld, er, et, br, bt, bz)


def stress_tie(k, r, t, W, fld, er, et, br, bt, bz):
    """only the push parts T_ij are taken from the wave.  What is kept fixes the rest, the wires' own share in it"""
    Br, Bt, u = fld(r, t)
    c, s, LS, LSS, w = np.cos(t), np.sin(t), u ** -0.5, u ** -1.5, W0
    Bb = Br * br + Bt * bt
    zz = (LS - LSS * (u - 1)) * Bb
    rr, tt = zz - 2 * LS * Br * br + LSS * Bb * Br * Br, zz - 2 * LS * Bt * bt + LSS * Bb * Bt * Bt
    rt, rz, tz = LSS * Bb * Br * Bt - LS * (Br * bt + Bt * br), 1j * LS * Br * bz, 1j * LS * Bt * bz
    T = (rr * c * c + tt * s * s - 2 * rt * s * c, rr * s * s + tt * c * c + 2 * rt * s * c, zz,
         (rr - tt) * s * c + rt * (c * c - s * s), rz * c - tz * s, rz * s + tz * c)
    P = ((er * LS * (bt - Bt * Bb / u) - et * LS * (br - Br * Bb / u)) * W).sum() / 2
    along = ((er * Br + et * Bt) ** 2 / (u - 1 + 1e-30) * W).sum() / ((er ** 2 + et ** 2) * W).sum()
    x, y, tot, A2 = r * c, r * s, 0, lambda z: abs(z) ** 2                       # noqa: E731
    xg, wg = leggauss(28)
    for q, wq in zip((xg + 1) * 1.75, wg * 1.75):
        for f in (np.arange(8) + 0.5) * np.pi / 16:
            px, py = q * math.cos(f), q * math.sin(f)
            cx, cy, sx, s_y = np.cos(px * x), np.cos(py * y), np.sin(px * x), np.sin(py * y)
            K = (cx * cy, cx * cy, cx * cy, -sx * s_y, -1j * sx * cy, -1j * cx * s_y)
            a, b, z, d, e, g = [(k_ * v * W).sum() for k_, v in zip(K, T)]
            fx, fy, fz = (px * a + py * d + k * e) / w, (px * d + py * b + k * g) / w, (px * e + py * g + k * z) / w
            o = (px * fx + py * fy + k * fz) / w
            v = 2 * (A2(d) + A2(e) + A2(g) - A2(fx) - A2(fy) - A2(fz)) - A2(a + b + z - o) / 3
            v += A2(o) + A2(a) + A2(b) + A2(z)
            Q = math.sqrt(q * q + k * k - w * w)
            tot += wq * q * np.pi / 4 / (2 * np.pi) ** 2 * v * math.exp(-Q * GAP) / (2 * Q)
    return 2 * math.pi * P / (3 * w * tot), along


# ------------------------------------------------- the ring street: light swung outward, lines round it
def ring(B, ed, closed=False, p=6):
    """h round the ring: k^2 int u^.5 h^2 = int w^2 u^1.5 h^2 - u^.5 ((r h)'/r)^2.  closed: no e_z at the walls"""
    xq, wq = leggauss(p + 2)
    L, dL = lag(p, xq)
    n, q = len(ed) - 1, len(xq)
    V, D, r, wr = np.zeros((n * q, n * p + 1)), np.zeros((n * q, n * p + 1)), [], []
    for e in range(n):
        h = (ed[e + 1] - ed[e]) / 2
        r, wr = r + list((ed[e + 1] + ed[e]) / 2 + h * xq), wr + list(h * wq)
        V[e * q:e * q + q, e * p:e * p + p + 1], D[e * q:e * q + q, e * p:e * p + p + 1] = L, dL / h
    if not closed:
        V, D = V[:, 1:-1], D[:, 1:-1]
    r = np.array(r)
    b, W = B(r), np.array(wr) * r * 2 * np.pi
    u = 1 + b * b
    C = D + V / r[:, None]
    A = (V.T * (W * W0 ** 2 * u ** 1.5)) @ V - (C.T * (W * u ** 0.5)) @ C
    N = (V.T * (W * u ** 0.5)) @ V
    v, U = la.eigh(A, N, subset_by_index=[len(N) - 1] * 2)
    k = math.sqrt(v[0])
    h = V @ U[:, 0]
    er, ez, P = k * h * u ** 0.5 / W0, (C @ U[:, 0]) * u ** 0.5 / W0, 0
    P = (er * h * W).sum() / 2
    Bb, LS, LSS = b * u ** 1.5 * h, u ** -0.5, u ** -1.5
    zz = (LS - LSS * b * b) * Bb
    tt = zz - 2 * LS * Bb + LSS * b * b * Bb
    xg, wg = leggauss(60)
    y, wy = (xg + 1) * 1.5, wg * 1.5
    J0, J2 = jv(0, np.outer(y, r)), jv(2, np.outer(y, r))
    S0, S2, z = J0 @ ((zz + tt) / 2 * W), J2 @ ((zz - tt) / 2 * W), J0 @ (zz * W)
    fr, fz = y * (S0 - S2) / W0, k * z / W0                                      # what is kept fixes these
    o = (y * fr + k * fz) / W0
    x = o ** 2 + z ** 2 + 2 * S0 ** 2 + 2 * S2 ** 2 - 2 * fr ** 2 - 2 * fz ** 2 - (z + 2 * S0 - o) ** 2 / 3
    Q = np.sqrt(y * y + k * k - W0 ** 2)
    tie = (wy * y * x * np.exp(-Q * GAP) / (2 * Q)).sum() / (2 * np.pi)
    return dict(n=k / W0, L=2 * math.pi * P / (3 * W0 * tie), rho=((np.sqrt(u) - 1) * W).sum(), r=r, ez=ez, P=P,
                push=((1 - 1 / np.sqrt(u)) * W).sum())


WALLS = (0.3143, 7.187, 16.63)


def shape(body=False, b=WALLS[0], a1=WALLS[1], a2=WALLS[2]):
    """lines between two walls: r B kept if currents fill the gap, r H kept if they run in the walls alone"""
    c = a1 * b / math.sqrt(1 + b * b)
    f = lambda r: a1 * b / r if body else c / np.sqrt(np.maximum(r * r - c * c, 1e-9))  # noqa: E731
    return lambda r: np.where((r > a1) & (r < a2), f(r), 0)


def reach(ed, far=130):
    ed, d = list(ed), ed[-1] - ed[-2]
    while ed[-1] < far:
        ed.append(ed[-1] + d)
        d *= 1.4
    return ed


RINGED = reach([0, WALLS[1] / 2, WALLS[1], sum(WALLS[1:]) / 2, WALLS[2]])
KNOTS = np.array([0, 2, 4, 6, 8, 10, 12.5, 15, 18, 22, 27, 33.0])
SPREAD = np.array([0, 0, 0.015, 0.062, 0.161, 0.315, 0.185, 0.084, 0.035, 0.010, 0.002, 0])  # found by a search


def out_of_round(M, e, J=2, p=6, bend=0.1):
    """lines r (1 + e (wall/r)^M cos M angle) in the gap, the lump on the inner wall"""
    b, a1, a2 = WALLS
    t1, t2 = math.log(a1), math.log(a2)
    ed = np.r_[np.linspace(math.log(0.4), t1, 6), np.linspace(t1, t2, 9)[1:], np.linspace(t2, math.log(110), 9)[1:]]
    ne, n = len(ed) - 1, np.arange(J) * M
    th = (np.arange(8 * J) + 0.5) * np.pi / (8 * J)
    C, S = np.cos(np.outer(th, np.arange(J))), -n * np.sin(np.outer(th, np.arange(J)))
    xq, wq = leggauss(p + 3)
    L, dL = lag(p, xq)
    nf, ha, hn = ne * p * J, Heap(), Heap()
    for q in range(ne):
        hh, c = (ed[q + 1] - ed[q]) / 2, (ed[q + 1] + ed[q]) / 2
        t, gap = c + hh * xq, t1 < c < t2
        s = np.pi * (t - t1) / (t2 - t1)
        tau = t + 1j * bend * np.sin(s) * gap
        tp = 1 + 1j * bend * np.cos(s) * np.pi / (t2 - t1) * gap
        en = (e * (1 - M) * np.exp(-M * (tau - t1)) * gap)[:, None]
        h2 = np.exp(2 * tau)[:, None] * (1 + 2 * en * np.cos(th) + en * en)
        blocks(C, S, L, dL, legvander(xq, p - 1), (wq * hh * tp)[:, None] * 2 * np.pi / (8 * J), hh * tp, h2,
               1 + gap * (b * a1) ** 2 / h2, ha, hn, q * p * J, nf + q * p * J)
    N = nf + (ne * p + 1) * J
    k = near(ha.out(N, np.arange(N - J)), hn.out(N, np.arange(N - J)), 1.0052 * W0, 3)
    return k[np.argmin(abs(k - 1.0051 * W0))]


def brace(B, R, bore=0.0, N=600):
    """least holder in the cross-cut, all round alike: no part pulls or pushes harder than it weighs"""
    e = np.linspace(0, R, N + 1)
    c, dr = (e[1:] + e[:-1]) / 2, R / N
    u = 1 + B(c) ** 2
    Tr, Tt, w = 1 - 1 / np.sqrt(u), 1 - np.sqrt(u), 2 * np.pi * c * dr
    I, D = sp.identity(N), sp.diags([-e[:-1] / dr, e[1:] / dr], [0, 1], shape=(N, N + 1))
    M = sp.diags([0.5 * np.ones(N)] * 2, [0, 1], shape=(N, N + 1))
    A = sp.vstack([sp.hstack([M, -I]), sp.hstack([-M, -I]), sp.hstack([D, -I]), sp.hstack([-D, -I])]).tocsc()
    no = (0, 0)
    bd = [(None, None) if x >= bore else no for x in e[:-1]] + [no] + [(0, None) if x > bore else no for x in c]
    best = linprog(np.r_[np.zeros(N + 1), w], A_ub=A, b_ub=np.r_[Tr, -Tr, Tt, -Tt], bounds=bd).fun
    S = np.r_[Tr[0], (Tr[1:] + Tr[:-1]) / 2, 0]
    lines = (w * (np.sqrt(u) - 1)).sum()
    return (w * Tr).sum() / lines, best / lines, (w * abs(D @ S - Tt)).sum() / lines, lines


# ------------------------------------------------- the checks
def field(b, ell):
    return b * math.sqrt(3 * 299792458.0 ** 4 / (8 * math.pi * 6.6743e-11 * ell ** 2) * 1.25663706212e-6)


def c1():
    def plain(beta):                                                             # even field, along it, below the gap
        f = lambda t: math.exp(-t) * (beta * t / math.tanh(beta * t) - 1) / t    # noqa: E731
        g = lambda y: f(math.exp(y)) * math.exp(y)                               # noqa: E731
        return quad(f, 0, 1 / beta)[0] + quad(g, -math.log(beta), 4.1, limit=400)[0]

    def pairs(x):                                                                # lowest level, light of x gaps
        p0 = math.sqrt(x * x - 1)
        f = lambda p: 1 / ((1 + p * p) ** 1.5 * 4 * (p * p - p0 * p0))           # noqa: E731
        g = lambda p: 1 / ((1 + p * p) ** 1.5 * 4 * (p + p0))                    # noqa: E731
        return 6 * (quad(g, 0, 2 * p0, weight="cauchy", wvar=p0, limit=400)[0] + quad(f, 2 * p0, np.inf)[0])
    grow = plain(1e6) / plain(1e4) / 100
    fall = pairs(100.0) * 1e4
    out = []
    for ell, rh in zip(ELL, RH):
        w = W0 * 1.973269804e-16 / rh                                            # GeV
        x = field(0.29, ell) / 4.414005e9 * (0.51099895e-3 / w) ** 2 * 2 * AL / math.pi * (2 if MUT.get("C1") else 1)
        kinds = ((1, 5e-4, 1), (1, 0.106, 1), (1, 1.78, 1), (3, 2e-3, 8), (3, 5e-3, 1), (3, 0.094, 1), (3, 1.27, 8),
                 (3, 4.18, 1))
        q = sum(n * (c / 27 if n == 3 else 1) for n, m, c in kinds if 2 * m < w)
        out.append((w / 2 / 0.511e-3, x, math.sqrt(x), math.sqrt(x * q)))
    return ("below the gap the answer grows by %.3f of the field's growth; far over it, times (gaps)^2: %.3f (-3/2); "
            "light is %.0f and %.0f gaps, answer -%.2e and -%.2e at the rim, one at %.0f a and %.0f a; all kinds %.0f a "
            "and %.0f a"
            % (grow, fall, out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], out[0][3], out[1][3])), (
        abs(grow - 1) < 2e-3 and abs(fall + 1.5) < 2e-3 and abs(out[0][1] / 8.90e5 - 1) < 0.01
        and abs(out[1][1] / 3.42e4 - 1) < 0.01)


def c2():
    v = [yee(5.0, 0.29, n) for n in (12, 18)]
    f = lambda x, y: (y * 18 ** 2 - x * 12 ** 2) / (18 ** 2 - 12 ** 2)           # noqa: E731
    n, L = f(v[0][0], v[1][0]) / W0, f(v[0][1][0], v[1][1][0])
    return "n_eff %.5f, a whole passage %.2f l, %.3f of the electric side along the lines" % (n, L, v[1][1][1]), (
        abs(n - 1.01177) < 2e-5 and abs(L - 23.81) < 0.05 and abs(v[1][1][1] - 0.22) < 0.01)


def c3():
    v = [x for m in (1, 8) for x in smeared(5.0, m, 0.29, 0.02, 40, 0.125, nev=8)]
    best = max(x[0] for x in v if x[1] > -1e-3)
    core = [x for x in v if x[2] > 0.5]
    t = max(core, key=lambda x: x[2]) if core else (0, 1, 0)
    return ("radius 5, soft and nearly sharp rim: greatest n of any shape %.3f (held needs over 1); the one most in the "
            "core lasts %.0f clocks" % (best, 0.5 / t[1])), best < 0.99 and 5 < 0.5 / t[1] < 25


def c4():
    v = [sharp(10.0, 0.29), sharp(20.0, 0.29)]
    t = [0.5 / z.imag for z in v]
    s = math.log(t[1] / t[0]) / math.log(2)
    a = 20 * (11 * FAR[0] / t[1]) ** (1 / s)
    return ("sharp rim, radius 10 and 20: n %.4f and %.4f, %.0f and %.0f clocks, as radius^%.1f; to last the street "
            "%.0f r_h, %.0e E" % (v[0].real / W0, v[1].real / W0, t[0], t[1], s, a, 30.6 * (a / 5.16) ** 2 / 2)), (
        75 < t[0] < 92 and 600 < t[1] < 800)


def c5():
    k = [Round(a, 0.29).solve() for a in (20.0, 28.0)]
    v = [smeared(20.0, 1, 0.29, nu, 48, 20 / 48)[0] for nu in (1e-2, 3e-3)]
    im = v[1][1] - (v[0][1] - v[1][1]) * 3 / 7
    fold = 8 / math.log(k[0].imag / k[1].imag)
    return ("soft rim, radius 20: n %.6f, lost %.2e a clock; other method %.6f, %.2e; radius 28: %.1e, e-fold each %.1f "
            "r_h"
            % (k[0].real / W0, 2 * k[0].imag, v[1][0], 2 * im, 2 * k[1].imag, fold)), (
        k[0].real > W0 and abs(k[0].real / W0 - v[1][0]) < 5e-6 and abs(im / k[0].imag - 1) < 0.25 and 2.0 < fold < 2.4)


def c6():
    out = []
    for mu, b, a1, a2 in ((2.0, 0.2, 25.0, 40.0), (12.0, 0.17, 41.0, 53.0)):
        k1, k2 = [Round(a, b, mu, ne=18, bend=0.25).solve(guess(b, 0.4)) for a in (a1, a2)]
        r = Round(a2, b, mu, bend=0.0)
        r.solve(k2.real)
        L, rate = tie_plain(*r.points(), k2.real), math.log(k1.imag / k2.imag) / (a2 - a1)
        for X in FAR:                                                            # one in 100 lost over the street
            a = a2 + math.log(k2.imag / (0.005 / (L * X))) / rate * (0 if MUT.get("C6") else 1)
            out.append((a, Round.lines(Round(a, b, mu, Ns=2, ne=1)) * L * PER))
    return "round, even falling-off: %.0f r_h, %.0f E and %.0f, %.0f E of lines; long along its lines: %.0f, %.0f E " \
           "and %.0f, %.0f E; a holder doubles it" % tuple(x for o in out for x in o), (
               330 < out[0][1] < 420 and 130 < out[2][1] < 200 and 220 < out[3][1] < 340)


def c7():
    m, w = ring(shape(True), RINGED), ring(shape(bool(MUT.get("C7"))), RINGED)
    return "r B kept: n %.6f, %.3f l, %.2f E; r H kept: n %.6f, %.3f l, %.2f E" % (
        m["n"], m["L"], m["rho"] * m["L"] * PER, w["n"], w["L"], w["rho"] * w["L"] * PER), (
        abs(m["n"] - 1.005095) < 2e-6 and abs(m["L"] - 30.214) < 0.01 and abs(w["n"] - 1.004420) < 2e-6
        and abs(w["L"] - 31.799) < 0.01)


def c8():
    m = ring(lambda r: np.interp(r, KNOTS, SPREAD * (0.8 if MUT.get("C8") else 1)), reach(KNOTS, 120))
    E = m["rho"] * m["L"] * PER
    z, best, _s, _l = brace(lambda r: np.interp(r, KNOTS, SPREAD), 33.0)
    return "currents spread over the ring: n %.5f, %.1f l, lines %.1f E, with the least holder %.0f E" % (
        m["n"], m["L"], E, E * (1 + max(z, best))), 69 < E < 70 and 135 < E * (1 + max(z, best)) < 139


def c9():
    z, best, skin, lines = brace(shape(), 20.0, bore=0 if MUT.get("C9") else WALLS[1] - 0.05)
    E = 81.56
    p = 1 - 1 / math.sqrt(1 + WALLS[0] ** 2)
    hoop = p * 2 * math.pi * WALLS[1] ** 2 / lines
    stiff = 4 * 3 ** 2 * hoop                                                    # p = 3 Y I/r^3, Y its weight, r/3 thick
    return ("over the lines' weight: pull along the way %.3f; least braces in the cut, bore free, %.3f; two bare walls "
            "%.2f, so all told %.0f or %.0f E; inner wall r/3 thick, not to buckle: %.0f times the lines" % (
                z, best, skin, E * (1 + max(z, best)), E * (1 + skin), stiff)), (
        abs(z - 0.978) < 0.003 and 0.97 < best < 1.02 and 2.25 < skin < 2.42)


def c10():
    e8 = [out_of_round(8, e).imag / e ** 2 for e in (1e-3, 3e-4)]
    k4 = [out_of_round(4, e, J=4).imag for e in (0.02, 0.04)]
    k3 = out_of_round(7 if not MUT.get("C10") else 9, 1e-3).imag
    c4_ = k4[1] / 0.04 ** 4
    lim = [math.sqrt(0.005 / (30 * X) / e8[0]) for X in FAR]
    lim4 = [(0.005 / (30 * X) / c4_) ** 0.25 for X in FAR]
    return ("lost: %.3f and %.3f e^2 for 8 waves round the ring; 7 waves %.0e e^2; 4 waves as e^%.1f; one in 100 over "
            "the street: e under %.1e and %.1e (8 waves), %.0e and %.0e (4 waves)" % (
                e8[0], e8[1], abs(k3) / 1e-6, math.log2(k4[1] / k4[0]), *lim, *lim4)), (
        abs(e8[0] / e8[1] - 1) < 0.01 and 0.3 < e8[0] < 0.42 and abs(k3) / 1e-6 < 1e-4
        and 3.8 < math.log2(k4[1] / k4[0]) < 4.2)


def c11():
    m = ring(shape(), RINGED)
    at = [m["ez"][np.argmin(abs(m["r"] - x))] for x in WALLS[1:]]
    rate = sum(0.5 * e * e * 2 * np.pi * x for e, x in zip(at, WALLS[1:])) / m["P"] * (2 if MUT.get("C11") else 1)
    lim = [-math.log(0.9) / (rate * m["L"] * X) for X in FAR]
    c = WALLS[1] * WALLS[0] / math.sqrt(1 + WALLS[0] ** 2)
    p = lambda r: 1 - math.sqrt(1 - c * c / r / r)                               # noqa: E731
    h = 1e-5
    need = -(p(WALLS[1]) + WALLS[1] * (p(WALLS[1] + h) - p(WALLS[1] - h)) / 2 / h)
    return ("walls of admittance g take %.5f g of the light a clock; 90 in 100 through one passage: g under %.1e and "
            "%.1e; the inner hoop is steady if d(pull)/dr > %.5f = sqrt(1 + b^2) - 1" % (rate, *lim, need)), (
        abs(rate / 0.004174 - 1) < 0.02 and abs(need - 0.04823) < 2e-5 and 0.9e-8 < lim[0] < 1.1e-8)


def c12():
    out = []
    for b in (0.2532, 0.29, 0.3143, 1.0):
        z = np.linspace(0, 2, 20001)
        U = 1 + b * b + z * z
        push = b * b / np.sqrt(U) + 1 - np.sqrt(U)
        if MUT.get("C12"):
            push = push - z * z
        bill = np.sqrt(U) - 1 + np.maximum(push, 0)
        out.append((bill.min() / bill[0], (math.sqrt(1 + 4 * b * b) - 1) / 2 * math.sqrt(1 + b * b) / b ** 2))
    return "lines along the way as well: %s of the bill" % ", ".join("%.3f" % x[0] for x in out), all(
        abs(x - y) < 1e-3 for x, y in out)


def c13():
    out = []
    for b, a1, a2 in ((0.05, 5.08, 20.73), (0.25, 4.14, 16.24)):
        m = ring(shape(b=b, a1=a1, a2=a2), list(np.linspace(a1, a2, 4)), not MUT.get("C13"), 8)
        c = a1 * b / math.sqrt(1 + b * b)
        b2 = c / math.sqrt(a2 * a2 - c * c)
        A3 = math.pi * a1 * a1 * b / b2                                          # as many lines back as forth
        ax = (math.sqrt(1 + b * b) - 1) * math.pi * a1 * a1 + (math.sqrt(1 + b2 * b2) - 1) * A3
        hold = max((1 - 1 / math.sqrt(1 + b2 * b2)) * 2 * (math.pi * a2 * a2 + A3), abs(m["push"] - ax))
        out.append([x * m["L"] * PER for x in (m["rho"], ax, hold)] + [m["L"]])
    return "lines round %.0f, along %.0f, outer hoop %.0f E, street %.0f l; or %.0f, %.0f, %.0f E, %.0f l" % tuple(
        x for o in out for x in o), 150 < sum(out[0][:3]) < 165 and 215 < sum(out[1][:3]) < 240


CHECKS = [("C%d" % i, f) for i, f in enumerate((c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13), 1)]


def main(argv):
    if argv[:1] == ["--mutants"]:
        caught = 0
        for n, f in CHECKS:
            MUT.clear()
            MUT[n] = True
            try:
                ok = f()[1]
            except Exception:                                                    # a mutant may break the sum outright
                ok = False
            caught += not ok
            print("%-4s %s" % (n, "NOT CAUGHT" if ok else "caught"), flush=True)
        MUT.clear()
        print("mutants caught %d of %d" % (caught, len(CHECKS)))
        return int(caught != len(CHECKS))
    good, t0 = 0, time.time()
    for n, f in CHECKS:
        t1 = time.time()
        t, ok = f()
        good += bool(ok)
        print("%-4s %-4s %s [%.0f s]" % ("ok" if ok else "FAIL", n, t, time.time() - t1), flush=True)
    print("%d of %d, %.0f s" % (good, len(CHECKS), time.time() - t0))
    return int(good != len(CHECKS))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
