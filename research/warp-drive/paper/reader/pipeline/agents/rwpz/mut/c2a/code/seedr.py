"""WP-Z: the seed radius R_s(u, v) of lem:tl5-seed (five-dimensional Schwarzschild-Tangherlini, F(R) = e^(v-2u)(u+1)/(u-1),
F(R) = e^(2R)(R-1)/(R+1)) in TMK/Ball arithmetic, for the weights z, zb of def:tl5-hf-current as functions of (u, v).

The three functions below are copied verbatim from prodbg.py (md5 0cb8e30e..., PHI-G's reviewed production background,
lines 596-650), so that cpl.py can use them without importing prodbg (which patches cells3 at import and imports phic and
flint).  wpz_selftest.py checks that the copied source equals prodbg's text and that the values agree."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, 'eng'), HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import tmk as TK
import ball as BL
from ball import Ball, U as UR, ETA
import bjet as BJ
from bjet import BJet

PRODBG_LINES = (596, 650)


def _Gfun(R):
    """G(R) = 2R + log((R - 1)/(R + 1)) for TMK or BJet R"""
    return R * 2.0 + ((R + (-1.0)) * (R + 1.0).recip()).log()


def seed_tmk(Ut, Vt, newton=None):
    """R_s over the cells as a TMK: R~ (a polynomial, Newton in TMK arithmetic with the radii dropped), the residual
    r = G(R~) - H enclosed, and R_s = R~ - r f(eta)/2 with f(eta)/2 = 1/G'(eta) enclosed over the hull of R~ widened
    by sup|r|/2 (G' >= 2 on R > 1, f increasing)"""
    K = TK.K
    H = Vt - Ut * 2.0 + ((Ut + 1.0) * (Ut + (-1.0)).recip()).log()
    h0 = H.c[0]
    # float start at the centres: 2R + log((R-1)/(R+1)) = h0, R > 1
    R0 = np.maximum(h0 / 2, 1.5)
    for _ in range(60):
        g = 2 * R0 + np.log((R0 - 1) / (R0 + 1)) - h0
        R0 = np.maximum(R0 - g * (1 - R0 ** -2) / 2, 1 + 1e-12)
    R = TK.TMK.const(R0)
    for _ in range(newton if newton is not None else K + 3):
        f = (R * R).recip() * (-1.0) + 1.0
        R = R - (_Gfun(R) - H) * f * 0.5
        R = TK.TMK(R.c.copy())
    r = _Gfun(R) - H
    rho = r.absup() * 0.5 * (1 + 8 * UR) + ETA
    _, lo, hi = R._hull3()
    Xlo = (lo - rho) * (1 - 4 * UR) - ETA; Xhi = (hi + rho) * (1 + 4 * UR) + ETA
    assert np.all(Xlo > 1), 'seed: R not above 1'
    flo = ((Ball(Xlo) * Ball(Xlo)).recip() * (-1.0) + 1.0) * 0.5
    fhi = ((Ball(Xhi) * Ball(Xhi)).recip() * (-1.0) + 1.0) * 0.5
    q = BL.from_interval(flo.lower(), fhi.upper())
    return R - r * q, dict(res=float(np.max(r.absup())), width=float(np.max(q.rad)))


def seed_jets(Ut, Vt, uj, N):
    """jets in (u, v, x) of R_s and W_s (TMK coefficients)"""
    Rs, info = seed_tmk(Ut, Vt)
    idx, pos, _, _ = BJ.basis(N)
    R = BJet.const(Rs, N)
    g = (uj * uj).recip() * (-1.0) + 1.0
    ig = g.recip()
    for n in range(1, N + 1):
        f = (R * R).recip() * (-1.0) + 1.0
        Fu = f * ig * (-1.0)
        Fv = f * (0.5 * (1 + 1e-5))
        for a in idx:
            if sum(a) != n or a[2] != 0:
                continue
            if a[0] >= 1:
                src = Fu.c[pos[(a[0] - 1, a[1], 0)]] * (1.0 / a[0]) if a[0] in (1, 2, 4) else Fu.c[pos[(a[0] - 1, a[1], 0)]] / float(a[0])
            else:
                src = Fv.c[pos[(0, a[1] - 1, 0)]] * (1.0 / a[1]) if a[1] in (1, 2, 4) else Fv.c[pos[(0, a[1] - 1, 0)]] / float(a[1])
            R.c[pos[a]] = src
    f = (R * R).recip() * (-1.0) + 1.0
    W = (f * ig * 0.5).log() * 0.5
    return R, W, info
