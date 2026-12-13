#!/usr/bin/env python3
"""E3d: the multiplier X = d_v + c(u) Lb with c = f(-u)/2 + c_add (c_add > 0 breaks the Killing property but removes the
degeneracy of the transversal weight near the horizon).  Seed over [-10, -1.1] x [1/2, 7/2] and approximant on Pi,
crude tensor bookkeeping of E3; scalar (principal) rates of E2 alongside."""
import sys
import numpy as np
sys.path.insert(0, '.')
import e2_vectorfield as E2
import e3_tensor as E3

src = open('e3_tensor.py').read()
ns_ = {}
src = src.replace("    c = (1 - 1 / U3 ** 2) / 2\n    normX", "    c = (1 - 1 / U3 ** 2) / 2 + CADD[0]\n    normX")
src = src.replace("def tensor_rates(G, u, v, r, kap, s1, s2, band):",
                  "CADD = [0.0]\ndef tensor_rates(G, u, v, r, kap, s1, s2, band):")
exec(compile(src, 'e3mod', 'exec'), ns_)
# CADD must exist before geometry is called; exec defined it after geometry's def but geometry reads the global at call
nxg = 21
xg = np.cos(np.pi * (np.arange(nxg) + 0.5) / nxg)[::-1]
xs = np.concatenate(([-1 + 1e-4], xg, [1 - 1e-4]))
band = np.ones(len(xs), bool)
uD = np.sort(-1.1 - 8.9 * (1 - np.cos(np.pi * np.arange(49) / 48)) / 2)
vD = np.linspace(0.5, 3.5, 37)
X3D = xs[None, None, :] * np.ones((len(uD), len(vD), 1))
U3D = uD[:, None, None] * np.ones((1, len(vD), len(xs)))
Rj, Wj, Zj = E3.seed_jets(uD, vD, len(xs))
nt, ns = 61, 37
t = np.cos(np.pi * np.arange(nt) / (nt - 1))[::-1]
sig = np.cos(np.pi * np.arange(ns) / (ns - 1))[::-1]
u = -1 + E2.a_ch * np.sinh(E2.xi_a + (t + 1) * E2.h_xi)
v = (21 * sig + 43) / 40
X3 = xs[None, None, :] * np.ones((nt, ns, 1))
U3 = u[:, None, None] * np.ones((1, ns, len(xs)))
Zc = np.load(E2.NPZ)
J = {k: E3.jets_from_cheb(Zc[k], t, sig, xs) for k in ('R', 'm', 'n', 'W', 's')}
Rs, Ws, Zs = E3.seed_jets(u, v, len(xs))
for cadd in (0.0, 0.1, 0.3, 1.0):
    ns_['CADD'][0] = cadd
    GD = ns_['geometry'](Rj, Zj, Zj, Wj, Zj, X3D, U3D)
    bD = E3.optimise(GD, uD, vD, band)
    Ga = ns_['geometry'](J['R'], J['m'], J['n'], J['W'], J['s'], X3, U3)
    ba = E3.optimise(Ga, u, v, band)
    Gs = ns_['geometry'](Rs, Zs, Zs, Ws, Zs, X3, U3)
    bs = E3.optimise(Gs, u, v, band)
    # scalar principal rates (E2 form) for the same multiplier on Pi
    cprof = (1 - 1 / u ** 2) / 2 + cadd
    Bc = cprof[:, None, None] * np.ones((1, ns, len(xs)))
    Bcu = (1 / u ** 3)[:, None, None] * np.ones((1, ns, len(xs)))
    best = None
    for r in (0.2, 0.5, 1, 2, 3, 5):
        al = E2.rates(Ga['g'], Ga['dg'], Ga['lgd'], Ga['E2W'], Ga['Gx'], Ga['beta'], Ga['betad'], 1.0, Bc, Bcu, [r])[r]
        e, Iu, Iv, _, _ = E2.gronwall(al, r, u, v, band)
        best = e if best is None else min(best, e)
    print('c_add = %.1f: crude tensor log10 F^2: seed over D* %.2f, seed on Pi %.2f, approximant on Pi %.2f; '
          'scalar (principal) on Pi %.2f; norm factor max 1/c on Pi %.1f'
          % (cadd, bD[0], bs[0], ba[0], best, (1 / cprof).max()))
