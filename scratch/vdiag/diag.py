# Where on the (2,1)/(2,2) v-strip does the mismatch of the two elements sit, field by field?
import sys, os, numpy as np, pickle
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
import overlapK as OK
from numpy.polynomial import chebyshev as Ch
OK.flint.ctx.prec = 256
Z = pickle.load(open(sys.argv[1], 'rb')); L = OK.rep.layout('s1AB')
i, j = 1, 0                                   # element (2,1), zero-based
S, _ = OK.overlap.strips(L, i, j)
S = [s for s in S if float(s[0][1] - s[0][0]) >= 1e-3 and float(s[1][1] - s[1][0]) >= 1e-3]
el = lambda a, b: (L['xi'][a][0], L['xi'][a][1], L['v'][b][0], L['v'][b][1])
for (xr, vr, kind, nb) in S:
    if kind != 'v': continue
    xc, xh, vc, vh = (xr[0] + xr[1]) / 2, (xr[1] - xr[0]) / 2, (vr[0] + vr[1]) / 2, (vr[1] - vr[0]) / 2
    print('strip', kind, 'xi', [float(q) for q in xr], 'v', [float(q) for q in vr], 'neighbours', nb)
    for F in OK.FN:
        Ce = Z['%d_%d_%s' % (i, j, F)]
        for (a, b) in nb:
            Co = Z['%d_%d_%s' % (a, b, F)]
            nd = [max(p, q) for p, q in zip(Ce[1].shape, Co[1].shape)]; nd = [max(q - 1, 1) for q in nd]
            ca = OK.strip_coeffs_signed(Co, (xc, xh, vc, vh), el(a, b), nd)
            cb = OK.strip_coeffs_signed(Ce, (xc, xh, vc, vh), el(i, j), nd)
            d = np.array([float((x - y).mid()) for x, y in zip(ca.ravel(), cb.ravel())]).reshape(ca.shape)
            A = np.abs(d)
            prof_t = A.sum(axis=(1, 2)); prof_s = A.sum(axis=(0, 2)); prof_x = A.sum(axis=(0, 1))
            tt = np.linspace(-1, 1, 9); ss = np.linspace(-1, 1, 9); xx = np.linspace(-1, 1, 9)
            V = Ch.chebgrid3d(tt, ss, xx, d)
            print(' %s vs (%d,%d): sum|coef| %.2e; max|diff| on 9^3 grid %.2e' % (F, a + 1, b + 1, A.sum(), np.abs(V).max()))
            print('   max over (v, x) at xi points (t = -1..1):', ' '.join('%.1e' % np.abs(V[k]).max() for k in range(9)))
            print('   max over (xi, x) at v points (s = -1..1):', ' '.join('%.1e' % np.abs(V[:, k]).max() for k in range(9)))
            print('   max over (xi, v) at x points (x = -1..1):', ' '.join('%.1e' % np.abs(V[:, :, k]).max() for k in range(9)))
            print('   coef mass by degree, last 5 in t / s / x: %s / %s / %s' % (
                ' '.join('%.0e' % q for q in prof_t[-5:]), ' '.join('%.0e' % q for q in prof_s[-5:]),
                ' '.join('%.0e' % q for q in prof_x[-5:])), flush=True)
