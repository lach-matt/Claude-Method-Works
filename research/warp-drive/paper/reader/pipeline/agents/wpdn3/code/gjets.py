#!/usr/bin/env python3
"""WP-DN3: g-hat's jets on N1 = {u = -10} at (v, x0), for the hierarchy.

For each of the five fields of the double-null class (g1, g2, g3, W, b; ricci_sym.py's names) it returns three XJ jets
(xjet.py, here with the series variable du = u + 10 and the list index the dx-order): F, d_vF and d_v^2 F, each a
du-series of length LU (u-orders <= LU-1) times a dx-polynomial of order <= P (Taylor coefficients).  The u- and
x-derivatives are then taken on the jet (XJ.dv() is d/du here, XJ.dx() is d/dx), so every result carries exactly
the orders it is valid to.

g-hat = seed + (v - 1/2)^4 sum_j psi_j G^F_1j as in b7.py (the same blocks of case.txt, the same t(u) composition
and the same Newton series for the seed R_s(u, v)); only the x-order (P instead of 2) and the separation of the
v-order (<= 2) from the x-order are new.  Cross-checked against b7.corr_j2 / b7.metric_fields in hier_selftest.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, 'base')
for p in (os.path.join(BASE, 'b1'), BASE):
    if p not in sys.path:
        sys.path.insert(0, p)
from flint import arb, arb_series, ctx
import ghat
import b6
import b7
from xjet import XJ

FN = ['g1', 'g2', 'g3', 'W', 'b']


def ser(c, n):
    c = list(c)[:n]
    return arb_series(c + [arb(0)] * (n - len(c)), prec=n)


def xfun(x0, kind, P, LU):
    """x-only functions as XJ (constant in du): x, log(4(1-x^2)), log((1+x)/2), log((1-x)/2)"""
    X = arb_series([arb(x0), arb(1)], prec=P + 1)
    if kind == 'x':
        s = X
    elif kind == 'L4':
        s = (4 * (1 - X * X)).log()
    elif kind == 'lp':
        s = ((1 + X) / 2).log()
    elif kind == 'lm':
        s = ((1 - X) / 2).log()
    cs = s.coeffs() + [arb(0)] * (P + 1)
    return XJ([ser([cs[j]], LU) for j in range(P + 1)])


def const(a, P, LU):
    return XJ([ser([arb(a)], LU)] + [ser([], LU) for _ in range(P)])


def fromseries(s, P, LU):
    return XJ([ser(s.coeffs(), LU)] + [ser([], LU) for _ in range(P)])


class GhatJets:
    """g-hat's jets at the nodes xs, row by row in v."""

    def __init__(self, case, layout, xs, P=8, LU=7, D=6):
        assert LU <= D + 1
        self.P, self.LU, self.D, self.layout = P, LU, D, layout
        self.xs = [arb(x) for x in xs]
        b7.LB = LU
        blocks = b7.blocks_for(case, layout)
        self.tau, self.t0 = b7.tau_series(layout)
        col = ghat.Collapsed(blocks, self.t0, D)
        vb = b6.LAYOUTS[layout]['vbox']
        self.MX, self.vmeta = {}, {}
        for (j, F), mats in col.C.items():
            p, Nt, Ns, Me = col.meta[(j, F)]
            Tx = ghat.tmat(self.xs, Me, P)
            self.MX[(j, F)] = {(d, f): mats[d] * Tx[f].transpose() for d in range(D + 1) for f in range(P + 1)}
            mv = (b6.Q(vb[j - 1][0]) + b6.Q(vb[j - 1][1])) / 2
            hv = (b6.Q(vb[j - 1][1]) - b6.Q(vb[j - 1][0])) / 2
            self.vmeta[(j, F)] = (mv, hv, Ns)
        taus = [ser([arb(1)], LU)]
        for d in range(1, D + 1):
            taus.append(taus[-1] * self.tau)
        self.taus = taus
        self.fact = [1, 1, 2, 6, 24, 120, 720, 5040, 40320]

    def corr(self, v):
        """{F: (C, C_v, C_vv)} per node: lists over nodes of XJ"""
        P, LU, D = self.P, self.LU, self.D
        w = v - arb('0.5')
        A0, A1, A2 = w ** 4, 4 * w ** 3, 12 * w * w
        c, dd = arb(2), arb(3) / 80
        s0 = (v - c + dd) / (2 * dd)
        ph = b6.Phi_series(s0, 3)
        P0, P1, P2 = ph[0], ph[1] / (2 * dd), 2 * ph[2] / (2 * dd) ** 2
        psis = {1: (1 - P0, -P1, -P2), 2: (P0, P1, P2)}
        nx = len(self.xs)
        out = {}
        for F in ghat.FIELDS:
            acc = [[None, None, None] for _ in range(nx)]
            for j in (1, 2):
                mv, hv, Ns = self.vmeta[(j, F)]
                Ts = ghat.tmat([(v - mv) / hv], Ns, 2)
                q0, q1, q2 = psis[j]
                B0, B1, B2 = A0 * q0, A1 * q0 + A0 * q1, A2 * q0 + 2 * A1 * q1 + A0 * q2
                # G^(e)(du, dx) at each node: dx-Taylor coefficients of the du-series, e = sigma-order (as d/dv)
                G = [[[None] * (P + 1) for _ in range(3)] for _ in range(nx)]
                for f in range(P + 1):
                    for e in range(3):
                        rows = [Ts[e] * self.MX[(j, F)][(d, f)] for d in range(D + 1)]   # 1 x nx each
                        for ix in range(nx):
                            cs = [rows[d][0, ix] / self.fact[d] for d in range(D + 1)]
                            s = None
                            for d in range(LU):
                                t = self.taus[d] * cs[d]
                                s = t if s is None else s + t
                            G[ix][e][f] = s * (arb(1) / (hv ** e * self.fact[f]))
                for ix in range(nx):
                    g0, g1, g2 = (XJ(G[ix][e]) for e in range(3))
                    parts = (g0 * B0, g1 * B0 + g0 * B1, g2 * B0 + g1 * (2 * B1) + g0 * B2)
                    for k in range(3):
                        acc[ix][k] = parts[k] if acc[ix][k] is None else acc[ix][k] + parts[k]
            out[F] = acc
        return out

    def seed(self, v):
        """R_s, W_s and their v-derivatives (Taylor -> derivative) as du-series"""
        Rj, Wj, _ = b7.seed_series(v)
        R = (Rj.c[(0, 0)], Rj.c[(1, 0)], 2 * Rj.c[(2, 0)])
        W = (Wj.c[(0, 0)], Wj.c[(1, 0)], 2 * Wj.c[(2, 0)])
        return R, W

    def fields(self, v, ix, corr=None, seed=None, drop=None):
        """{name: (F, F_v, F_vv)} for g1 g2 g3 W b at row v, node ix (XJ jets).  drop: perturb for controls."""
        P, LU = self.P, self.LU
        corr = corr or self.corr(v)
        Rs, Ws = seed or self.seed(v)
        x0 = self.xs[ix]
        c = {F: corr[F][ix] for F in ghat.FIELDS}
        R = [fromseries(Rs[k], P, LU) + c['R'][k] for k in range(3)]
        W = [fromseries(Ws[k], P, LU) + c['W'][k] for k in range(3)]
        m, n, s = c['m'], c['n'], c['s']
        X = xfun(x0, 'x', P, LU)
        Pf = [((1 + X) * m[k] * 2 - (1 - X) * n[k]) / 3 for k in range(3)]
        Qf = [((1 - X) * n[k] * 2 - (1 + X) * m[k]) / 3 for k in range(3)]
        iR = R[0].inv()
        lnR = R[0].log()
        lnR_v = R[1] * iR
        lnR_vv = R[2] * iR - lnR_v * lnR_v
        L = [lnR, lnR_v, lnR_vv]
        g1 = [2 * L[k] - 2 * (Pf[k] + Qf[k]) for k in range(3)]
        g1[0] = g1[0] - xfun(x0, 'L4', P, LU)
        g2 = [2 * L[k] + 2 * Pf[k] for k in range(3)]
        g2[0] = g2[0] + xfun(x0, 'lp', P, LU)
        g3 = [2 * L[k] + 2 * Qf[k] for k in range(3)]
        g3[0] = g3[0] + xfun(x0, 'lm', P, LU)
        om = 1 - X * X
        b = [om * s[k] for k in range(3)]
        out = {'g1': g1, 'g2': g2, 'g3': g3, 'W': W, 'b': b}
        if drop:
            name, k, eps = drop
            out[name][k] = out[name][k] + eps
        return out


def ders(f3):
    """the ten derivative jets (u, v, x; total order <= 2) of a field from (F, F_v, F_vv), in b7.DERS order"""
    F, Fv, Fvv = f3
    Fu = F.dv()
    return [F, Fu, Fv, F.dx(), Fu.dv(), Fv.dv(), Fu.dx(), Fvv, Fv.dx(), F.dx().dx()]
