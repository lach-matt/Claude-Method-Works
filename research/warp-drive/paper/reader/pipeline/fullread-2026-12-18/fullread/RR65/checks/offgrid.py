"""Orientation only (not evidence for a bound): sample G of eq:cone-g off the Chebyshev grid,
and check R_app(r_s,x)=r_s, d_r R_app(r_s,x)=1 at sample x, with the printed coefficients.
Compares the sampled sup|G| with E-bar of lem:cone-residual-bound (1.7e-7, 8.7e-7).
"""
import os, sys, random
from flint import arb, ctx
sys.path.insert(0, os.path.dirname(__file__))
import nodes as Nd
from parse_tables import load, coeffs

ctx.prec = 128
random.seed(12345)
T = load()
for key, N, lam, Eb in (("c1", 40, arb(1), 1.7e-7), ("c2", 64, 1 / arb(10).sqrt(), 8.7e-7)):
    C = coeffs(T["raw"], key)
    Ca = {k: Nd.af(q) for k, q in C.items()}
    Tm1, D1m1, _ = Nd.cheb_all(arb(-1), N)
    a = [(Nd.RS if j == 0 else arb(0)) - sum((Ca[(i, j)] * Tm1[i] for i in range(N + 1)), arb(0)) for j in range(29)]
    b = [(arb(1) if j == 0 else arb(0)) - sum((Ca[(i, j)] * D1m1[i] for i in range(N + 1)), arb(0)) / Nd.ELL for j in range(29)]
    worst = 0.0
    worstR = 1e9
    for _ in range(400):
        t = arb(random.uniform(-1, 1))
        x = arb(random.uniform(-1, 1))
        r = Nd.CC + Nd.ELL * t
        Tt, D1t, D2t = Nd.cheb_all(t, N)
        Tx = Nd.cheb_all(x, 28)[0]
        d2S = sum((Ca[(i, j)] * D2t[i] * Tx[j] for i in range(N + 1) for j in range(29)), arb(0))
        Sv = sum((Ca[(i, j)] * Tt[i] * Tx[j] for i in range(N + 1) for j in range(29)), arb(0))
        av = sum((a[j] * Tx[j] for j in range(29)), arb(0))
        bv = sum((b[j] * Tx[j] for j in range(29)), arb(0))
        Rapp = Sv + av + bv * (r - Nd.RS)
        G = (1 + x ** 2) * d2S / Nd.ELL ** 2 + arb(4) / 9 * Nd.H_at(r, x, lam) * Rapp
        worst = max(worst, abs(float(G.mid())))
        worstR = min(worstR, float((Rapp - Nd.RS).mid()))
    # continuity at r_s: R_app(r_s,x) - r_s and slope - 1 at sample x
    x = arb(0.3)
    Tx = Nd.cheb_all(x, 28)[0]
    Tt, D1t, _ = Nd.cheb_all(arb(-1), N)
    Sv = sum((Ca[(i, j)] * Tt[i] * Tx[j] for i in range(N + 1) for j in range(29)), arb(0))
    dS = sum((Ca[(i, j)] * D1t[i] * Tx[j] for i in range(N + 1) for j in range(29)), arb(0)) / Nd.ELL
    av = sum((a[j] * Tx[j] for j in range(29)), arb(0)); bv = sum((b[j] * Tx[j] for j in range(29)), arb(0))
    print(f"{key}: sampled sup|G| over 400 random points = {worst:.3e} (E-bar {Eb:.1e}); min R_app - r_s = {worstR:.4f}")
    print(f"     at x=0.3: R_app(r_s)-r_s = {(Sv + av - Nd.RS).str(5)}, slope-1 = {(dS + bv - 1).str(5)}")
