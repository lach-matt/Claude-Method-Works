#!/usr/bin/env python3
"""E3c: the crude tensor constant of E3 as a function of u* (seed over [-10, u*] x [1/2, v*]) and on the far part of
Pi (approximant against seed), to price a shorter region."""
import sys
import numpy as np
sys.path.insert(0, '.')
import e2_vectorfield as E2
import e3_tensor as E3

def sl(G, iu, jv):
    out = {}
    for k, val in G.items():
        if k in ('g',):
            out[k] = val[:, :, iu][:, :, :, jv]
        elif k == 'dg':
            out[k] = val[:, :, :, iu][:, :, :, :, jv]
        elif k in ('lgd', 'betad'):
            out[k] = [q[iu][:, jv] for q in val]
        elif isinstance(val, np.ndarray) and val.ndim == 3:
            out[k] = val[iu][:, jv]
        else:
            out[k] = val
    return out

nxg = 21
xg = np.cos(np.pi * (np.arange(nxg) + 0.5) / nxg)[::-1]
xs = np.concatenate(([-1 + 1e-4], xg, [1 - 1e-4]))
band = np.ones(len(xs), bool)
uD = np.sort(-1.1 - 8.9 * (1 - np.cos(np.pi * np.arange(49) / 48)) / 2)
vD = np.linspace(0.5, 3.5, 37)
X3D = xs[None, None, :] * np.ones((len(uD), len(vD), 1))
U3D = uD[:, None, None] * np.ones((1, len(vD), len(xs)))
Rj, Wj, Zj = E3.seed_jets(uD, vD, len(xs))
GD = E3.geometry(Rj, Zj, Zj, Wj, Zj, X3D, U3D)
for ustar in (-6.0, -4.0, -3.0, -2.0, -1.5, -1.3, -1.1):
    iu = np.where(uD <= ustar + 1e-9)[0]
    for vstar in (1.6, 3.5):
        jv = np.where(vD <= vstar + 1e-9)[0]
        G = sl(GD, iu, jv)
        b = E3.optimise(G, uD[iu], vD[jv], band)
        print('seed over [-10, %5.2f] x [1/2, %.1f]: crude tensor log10 F^2 = %6.2f  (int a_o du = %.2f, int a_i dv = %.2f)'
              % (ustar, vstar, b[0], b[5], b[6]))
# approximant vs seed on the far part of Pi: u in [-4, ustar]
nt, ns = 61, 37
t = np.cos(np.pi * np.arange(nt) / (nt - 1))[::-1]
sig = np.cos(np.pi * np.arange(ns) / (ns - 1))[::-1]
u = -1 + E2.a_ch * np.sinh(E2.xi_a + (t + 1) * E2.h_xi)
v = (21 * sig + 43) / 40
X3 = xs[None, None, :] * np.ones((nt, ns, 1))
U3 = u[:, None, None] * np.ones((1, ns, len(xs)))
Zc = np.load(E2.NPZ)
J = {k: E3.jets_from_cheb(Zc[k], t, sig, xs) for k in ('R', 'm', 'n', 'W', 's')}
Ga = E3.geometry(J['R'], J['m'], J['n'], J['W'], J['s'], X3, U3)
Rs, Ws, Zs = E3.seed_jets(u, v, len(xs))
Gs = E3.geometry(Rs, Zs, Zs, Ws, Zs, X3, U3)
jv = np.arange(ns)
for ustar in (-3.0, -2.0, -1.5, -1.1):
    iu = np.where(u <= ustar + 1e-9)[0]
    ba = E3.optimise(sl(Ga, iu, jv), u[iu], v, band)
    bs = E3.optimise(sl(Gs, iu, jv), u[iu], v, band)
    print('Pi restricted to u <= %5.2f: approximant log10 F^2 = %6.2f, seed %6.2f (surcharge %.2f)'
          % (ustar, ba[0], bs[0], ba[0] - bs[0]))
