import numpy as np, sys
import sources as S, lemmaF as LF, evalapp as EA
for fn in sys.argv[1:]:
    Z = np.load(fn); Cd = {k: Z[k] for k in Z.files}
    ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
    tg = EA.nodes(41); sg = EA.nodes(31); xg = EA.gauss(9)
    F, U, V, X = S.approx_from_cheb(Cd, ch, tg, sg, xg, 2)
    geo = LF.pointwise(F, U, V, X, N=2, full=False)
    R = F['R'].val
    rr = (geo['ricN'] * R.ravel() ** 4 / np.sqrt(72)).reshape(U.shape)
    i, j, k = np.unravel_index(np.argmax(rr), rr.shape)
    print(fn, 'max resid %.3e at u=%.3f v=%.3f x=%.3f; median %.2e' % (rr.max(), U[i,j,k], V[i,j,k], X[i,j,k], np.median(rr)))
    for vv in (0.5, 0.6, 1.0, 2.0, 3.0, 3.4, 3.5):
        jj = np.argmin(np.abs(V[0,:,0]-vv))
        print('   v=%.2f: max over u,x %.2e;  at u <= -4: %.2e; u in [-2,-1.1]: %.2e' % (V[0,jj,0], rr[:,jj].max(), rr[U[:,0,0]<=-4, jj].max(), rr[U[:,0,0]>=-2, jj].max()))
    for uu in (-10, -9, -6, -3, -1.5, -1.1):
        ii = np.argmin(np.abs(U[:,0,0]-uu))
        print('   u=%.2f: max over v,x %.2e' % (U[ii,0,0], rr[ii].max()))
