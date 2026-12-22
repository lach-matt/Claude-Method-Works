#!/usr/bin/env python3
"""E5 (scoping): Chebyshev coefficient decay of the Richardson approximant (data/rcert5_C3R.npz) in t, sigma and x:
the geometric rate before the plateau gives an analyticity parameter rho per variable, hence the degree a spectral
approximant on Pi-sized elements needs for a residual 10^-k (the residual has two derivatives: k + ~2 log10(n^2))."""
import numpy as np
Z = np.load('/home/user/Claude-Method-Works/research/warp-drive/docket68/n1star/data/rcert5_C3R.npz')
Zr = np.load('/home/user/Claude-Method-Works/research/warp-drive/docket68/n1star/data/rcert5_C3.npz')
for k in ('R', 'm', 'n', 'W', 's'):
    C = Z[k]
    for ax, nm in ((0, 't'), (1, 'sigma'), (2, 'x')):
        other = tuple(a for a in range(3) if a != ax)
        prof = np.max(np.abs(C), axis=other)
        # fit log10 |c_i| = a - i log10 rho on the first part above the plateau
        lp = np.log10(prof + 1e-300)
        n = len(prof)
        i0, i1 = 1, max(4, int(0.6 * n))
        sl = np.polyfit(np.arange(i0, i1), lp[i0:i1], 1)[0]
        print('%s along %-5s: |c| max %.2e, at i = %2d: %.1e, last (i = %d): %.1e; fitted rate 10^%.3f per degree '
              '(rho = %.2f)' % (k, nm, prof[0], n // 2, prof[n // 2], n - 1, prof[-1], sl, 10 ** (-sl)))
# Richardson vs round-3: the difference of coefficients (the scheme error the extrapolation removed)
for k in ('R', 'm', 'W'):
    d = np.abs(Z[k] - Zr[k])
    print('|C_R - C_3| for %s: max %.2e, sum %.2e' % (k, d.max(), d.sum()))
