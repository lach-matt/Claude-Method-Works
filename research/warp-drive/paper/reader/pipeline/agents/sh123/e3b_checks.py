#!/usr/bin/env python3
"""E3b: checks on E3.  (1) the Kretschmann scalar of the approximant from the frame Riemann (Lorentzian contraction)
against 72/R^8 and the record's measured K/K_0; (2) where the curvature-operator ratio approximant/seed is large;
(3) the seed's tensor constant on Pi split by term: curvature only, frame only, both."""
import sys, itertools
import numpy as np
sys.path.insert(0, '.')
import e2_vectorfield as E2
import e3_tensor as E3


def kretsch(G_R, Rm):
    eps5 = np.array([-1.0, 1, 1, 1, 1])
    w = np.einsum('A,B,C,D->ABCD', eps5, eps5, eps5, eps5)
    return np.sum(Rm ** 2 * w, axis=(-4, -3, -2, -1))


def main():
    nt, ns = 41, 25
    t = np.cos(np.pi * np.arange(nt) / (nt - 1))[::-1]
    sig = np.cos(np.pi * np.arange(ns) / (ns - 1))[::-1]
    nxg = 25
    xg = np.cos(np.pi * (np.arange(nxg) + 0.5) / nxg)[::-1]
    xs = np.concatenate(([-1 + 1e-4, -0.999, -0.99], xg, [0.99, 0.999, 1 - 1e-4]))
    u = -1 + E2.a_ch * np.sinh(E2.xi_a + (t + 1) * E2.h_xi)
    v = (21 * sig + 43) / 40
    X3 = xs[None, None, :] * np.ones((nt, ns, 1))
    U3 = u[:, None, None] * np.ones((1, ns, len(xs)))
    Zc = np.load(E2.NPZ)
    J = {k: E3.jets_from_cheb(Zc[k], t, sig, xs) for k in ('R', 'm', 'n', 'W', 's')}
    # monkeypatch geometry to also return Rm: recompute via a local copy
    import types
    src = open('e3_tensor.py').read()
    ns_ = {}
    exec(compile(src.replace("return dict(g=g, dg=dg", "return dict(Rm=Rm, g=g, dg=dg"), 'e3m', 'exec'), ns_)
    Ga = ns_['geometry'](J['R'], J['m'], J['n'], J['W'], J['s'], X3, U3)
    Rj, Wj, Zj = E3.seed_jets(u, v, len(xs))
    Gs = ns_['geometry'](Rj, Zj, Zj, Wj, Zj, X3, U3)
    for tag, G in (('seed', Gs), ('approximant', Ga)):
        K = kretsch(G['R'], G['Rm'])
        K0 = 72 / G['R'] ** 8
        dev = K / K0 - 1
        print('%s: K/K_0 - 1: interior |x|<=0.9: min %.3f, max %.3f; at |x| >= 0.99: min %.3f, max %.3f'
              % (tag, dev[:, :, 3:-3][:, :, np.abs(xs[3:-3]) <= 0.9].min(),
                 dev[:, :, 3:-3][:, :, np.abs(xs[3:-3]) <= 0.9].max(),
                 dev[:, :, np.abs(xs) >= 0.99].min(), dev[:, :, np.abs(xs) >= 0.99].max()))
    ratio = Ga['Mnorm'] / Gs['Mnorm']
    for lab, sel in (('|x|<=0.5', np.abs(xs) <= 0.5), ('0.5<|x|<=0.9', (np.abs(xs) > 0.5) & (np.abs(xs) <= 0.9)),
                     ('0.9<|x|<0.99', (np.abs(xs) > 0.9) & (np.abs(xs) < 0.99)), ('|x|>=0.99', np.abs(xs) >= 0.99)):
        rr = ratio[:, :, sel]
        print('ratio ||2Riem|| approx/seed on %-13s: median %.3f, 90%% %.3f, max %.3f' %
              (lab, np.median(rr), np.quantile(rr, 0.9), rr.max()))
    i, j, k = np.unravel_index(np.argmax(ratio), ratio.shape)
    print('largest ratio at u = %.4f, v = %.4f, x = %.5f (approx %.3f, seed %.3f)' %
          (u[i], v[j], xs[k], Ga['Mnorm'][i, j, k], Gs['Mnorm'][i, j, k]))
    # the curvature of the approximant along the axis x = -1+1e-4 versus x = -0.99: smoothness of the extrapolation
    print('approx ||2Riem|| max over (u, v) at x = -1+1e-4, -0.999, -0.99, 0, 0.99, 0.999, 1-1e-4:',
          ['%.3f' % Ga['Mnorm'][:, :, kk].max() for kk in (0, 1, 2, 3 + nxg // 2, -3, -2, -1)])
    # (3) the seed's tensor constant by term
    band = np.ones(len(xs), bool)
    for lab, mult_M, mult_N in (('both', 1, 1), ('curvature only', 1, 0), ('frame only', 0, 1)):
        G = dict(Gs)
        G['Mnorm'] = Gs['Mnorm'] * mult_M + 1e-12
        G['nXk'] = Gs['nXk'] * mult_N
        b = E3.optimise(G, u, v, band)
        print('seed on Pi, %-15s: log10 F^2 = %.2f' % (lab, b[0]))


if __name__ == '__main__':
    main()
