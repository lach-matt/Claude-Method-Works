import numpy as np
import sources as S, lemmaF as LF, evalapp as EA
for fn in ('appC_R528_264_40_48.npz', 'appC2_R528_264_40_48.npz'):
    Z = np.load(fn); ch = S.Chart(-10., -1.1, .5, 3.5)
    F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, EA.nodes(41), EA.nodes(61), EA.gauss(13), 2)
    geo = LF.pointwise(F, U, V, X, N=2, full=False)
    Fs = S.seed(U, V, X, 2); gs = LF.pointwise(Fs, U, V, X, N=2, full=False)
    HS = geo['HS'].reshape(U.shape); mp = geo['mp'].reshape(U.shape); HSs = gs['HS'].reshape(U.shape)
    u = U[:, 0, 0]
    for um in (-1.3, -1.1):
        sel = U >= um - 0.0
        strip = (U >= -1.3)
        print('%s: max |Riem|_HS on D* %.2f (seed %.2f); on the strip u >= -1.3: approx %.2f seed %.2f; max m+ %.2f; max |s| %.2f, max |m|,|n| %.3f %.3f' %
              (fn, HS.max(), HSs.max(), HS[strip].max(), HSs[strip].max(), mp.max(), np.abs(F['s'].val).max(), np.abs(F['m'].val).max(), np.abs(F['n'].val).max()))
        break
    # where is the curvature excess largest
    ratio = HS / HSs
    i = np.unravel_index(np.argmax(HS - HSs), HS.shape)
    print('   largest excess |Riem| - seed at u=%.3f v=%.3f x=%.3f: %.2f vs %.2f; median ratio on strip %.2f' % (U[i], V[i], X[i], HS[i], HSs[i], np.median(ratio[U >= -1.3])))
