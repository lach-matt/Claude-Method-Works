"""S-APP (computed): map of the x-decay rate rho_x(u, v) per field from the M = 24 run (fit of log|c_k| over
k = 3..17 on the tail envelope), on a coarse (u, v) table, plus the spectra at a few points near (u*, 7/2)."""
import numpy as np
from xdecay import xcoef, fit_rate, G0, NAMES

Z = np.load(G0 + 'd1_M24_264.npz')
u, v, x = Z['u'], Z['v'], Z['x']
ubins = [-10, -6, -4, -3, -2, -1.6, -1.4, -1.3, -1.2, -1.15, -1.1]
vbins = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
for k in NAMES:
    c = xcoef(Z[k], x)
    r = fit_rate(c, 3, 17)
    print('field', k, ' rows: u-bins; columns: v-bins', vbins)
    for a, b in zip(ubins[:-1], ubins[1:]):
        iu = (u >= a - 1e-12) & (u <= b + 1e-12)
        row = []
        for p, q in zip(vbins[:-1], vbins[1:]):
            jv = (v >= p - 1e-12) & (v <= q + 1e-12)
            row.append(np.min(r[np.ix_(iu, jv)]))
        print('  u in [%6.2f,%6.2f]: ' % (a, b) + ' '.join('%5.2f' % y for y in row))
# spectra at the corner
for uu, vv in ((-1.1, 3.5), (-1.1, 2.5), (-1.1, 2.0), (-1.3, 3.5), (-2.0, 3.5)):
    i = np.argmin(np.abs(u - uu)); j = np.argmin(np.abs(v - vv))
    print('spectra at u = %.3f, v = %.3f' % (u[i], v[j]))
    for k in NAMES:
        c = xcoef(Z[k][i, j], x)
        print('  %s ' % k + ' '.join('%.1e' % abs(e) for e in c))
