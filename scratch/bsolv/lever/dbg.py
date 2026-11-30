import sys, pickle, numpy as np
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
import overlapK as K
K.flint.ctx.prec = 256
Z = pickle.load(open('../s2A_dd/tab_30_z.pkl', 'rb'))
L = K.rep.layout('s2A'); i, j = 1, 1
S, _ = K.overlap.strips(L, i, j)
el = lambda a, b: (L['xi'][a][0], L['xi'][a][1], L['v'][b][0], L['v'][b][1])
xr, vr, kind, nb = [s for s in S if s[2] == 'xi' and float(s[1][1]-s[1][0]) > 1][0]
xc, xh, vc, vh = (xr[0] + xr[1]) / 2, (xr[1] - xr[0]) / 2, (vr[0] + vr[1]) / 2, (vr[1] - vr[0]) / 2
print(K.flint.ctx.prec)
for F in ['m', 'n', 'R']:
    Ce = Z['%d_%d_%s' % (i, j, F)]; (a, b) = nb[0]; Co = Z['%d_%d_%s' % (a, b, F)]
    nd = [max(p, q) - 1 for p, q in zip(Ce[1].shape, Co[1].shape)]
    from numpy.polynomial import chebyshev as C
    _ = C.chebgrid3d(np.array([0.1]), np.array([0.2]), np.array([0.3]), np.ones((3,3,3)))
    for nm, CC, e in [('own', Ce, el(i, j)), ('nb', Co, el(a, b))]:
        c = K.strip_coeffs_signed(CC, (xc, xh, vc, vh), e, nd)
        r = np.array([float(x.rad()) for x in c.ravel()]).reshape(c.shape)
        print(F, nm, CC[1].shape, 'max rad', r.max(), 'argmax', np.unravel_index(r.argmax(), r.shape), 'c000', c[0,0,0], K.flint.ctx.prec)
