"""S-APP (computed from G0's stored level-3 rates): phi(u, v) = A(u) + B(v), A = int_{-10}^u a_o, B = int_{1/2}^v a_i,
for the D* approximant at the optimised mu, and for D_A (u* = -2).  Prints log10 e^{phi/2} on a coarse table: the factor
by which the weighted source norm eps_w = ||e^{-phi/2} 2Ric|| (G0 section 8.2) lets the pointwise residual exceed its
value at the data corner."""
import numpy as np, sys
G = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0/'
def cumtrap(y, x):
    out = np.zeros_like(y); out[1:] = np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(x)); return out
for tag, f, ka, kb in (('D* level 3, mu 1e-5', 'mu_appD_appC_R528_264_40_48.npz_-1.10_1e-05.npz', 'a_o', 'a_i'),
                        ('D* level 3 same-level', 'final_appD_appC_R528_264_40_48.npz_-1.10.npz', 'a_o3s', 'a_i3s'),
                        ('D_A level 3, mu 1e-4', 'mu_appD_appC_R528_264_40_48.npz_-2.00_0.0001.npz', 'a_o', 'a_i')):
    Z = np.load(G + f); u, v = Z['u'], Z['v']
    A = cumtrap(Z[ka], u); B = cumtrap(Z[kb], v)
    print('%s: A(u*) = %.2f, B(v*) = %.2f, log10 F^2 = log10(2 e^{A+B}) = %.2f' % (tag, A[-1], B[-1], np.log10(2) + (A[-1] + B[-1]) / np.log(10)))
    us = [-10, -6, -4, -3, -2, -1.6, -1.4, -1.3, -1.2, -1.15, -1.1]; vs = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
    print('   log10 e^{phi/2} at (u, v); columns v =', vs)
    for uu in us:
        if uu > u[-1] + 1e-9: continue
        Au = np.interp(uu, u, A)
        print('   u = %6.2f: ' % uu + ' '.join('%5.1f' % ((Au + np.interp(vv, v, B)) / 2 / np.log(10)) for vv in vs))
