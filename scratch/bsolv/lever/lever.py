# computed (floating point): on the dominant strip of element (2,2), the coefficient-sum bound of G_12 - G_22
# (what prop:appc-overlap uses) against the actual sup of the difference over a fine grid, values and derivatives
import sys, pickle, numpy as np, time
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
import overlapK as K
from numpy.polynomial import chebyshev as C
Z = pickle.load(open(sys.argv[1], 'rb'))
K.flint.ctx.prec = 256
L = K.rep.layout('s2A'); i, j = 1, 1
S, _ = K.overlap.strips(L, i, j)
S = [s for s in S if float(s[0][1] - s[0][0]) >= 1e-3 and float(s[1][1] - s[1][0]) >= 1e-3]
el = lambda a, b: (L['xi'][a][0], L['xi'][a][1], L['v'][b][0], L['v'][b][1])
for (xr, vr, kind, nb) in S:
    if kind != 'xi': continue
    xc, xh, vc, vh = (xr[0] + xr[1]) / 2, (xr[1] - xr[0]) / 2, (vr[0] + vr[1]) / 2, (vr[1] - vr[0]) / 2
    if float(vh) < 0.5: continue
    print('strip', [float(a) for a in xr], [float(a) for a in vr], 'neighbours', nb)
    for F in ['m', 'n', 'R', 'W', 's']:
        t0 = time.time(); print('prec', K.flint.ctx.prec)
        Ce = Z['%d_%d_%s' % (i, j, F)]; (a, b) = nb[0]; Co = Z['%d_%d_%s' % (a, b, F)]
        nd = [max(p, q) - 1 for p, q in zip(Ce[1].shape, Co[1].shape)]
        ca = K.strip_coeffs_signed(Co, (xc, xh, vc, vh), el(a, b), nd)
        cb = K.strip_coeffs_signed(Ce, (xc, xh, vc, vh), el(i, j), nd)
        d = np.array([float((x - y).mid()) for x, y in zip(ca.ravel(), cb.ravel())]).reshape(ca.shape)
        rad = max(float((x - y).rad()) for x, y in zip(ca.ravel(), cb.ravel()))
        tg = np.cos(np.pi * (np.arange(61) + 0.5) / 61); tg = np.concatenate([[-1.0], tg, [1.0]])
        out = []
        for der in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (0, 0, 2), (0, 0, 4), (2, 2, 0)]:
            dd = d.copy()
            for ax, k in enumerate(der):
                if k: dd = C.chebder(dd, m=k, axis=ax)
            vals = C.chebgrid3d(tg, tg, np.cos(np.pi * np.arange(161) / 160), dd)
            out.append((der, np.abs(dd).sum(), np.abs(vals).max()))
        print(' %s: deg %s, ball rad %.1e;' % (F, nd, rad), '; '.join('d%s sum|c| %.2e sup %.2e (x%.0f)' % (''.join(map(str, a)), s, m, s / m) for a, s, m in out), '(%.0f s)' % (time.time() - t0))
        sys.stdout.flush()
