"""tests of lie5.py on a few nodes (computed)"""
import sys, time, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c')
import sources as S, evalapp as EA, geom as Gm, lvl3b, growthmodel as GM
import lie5 as L

N0 = int(sys.argv[1]) if len(sys.argv) > 1 else 4
t0 = time.time()
Z = np.load('../g0/appC_R528_264_40_48.npz'); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
GZ = np.load('../g0c/growth_s1.npz')
tg, sg, xg = GZ['tg'][[3, 12, 20]], GZ['sg'][[2, 9, 16]], GZ['xg'][[1, 4, 7]]
F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, tg, sg, xg, N0)
B = L.Background(F, U, X, N0)
print('background %.1f s, P %d' % (time.time() - t0, B.P), flush=True)
# 1. metric compatibility
DG = B.cov(B.G); print('max |D g| =', np.abs(DG.a[0]).max(), ' scale', np.abs(B.G.a[0]).max())
DGi = B.cov(B.Gi); print('max |D g^-1| =', np.abs(DGi.a[0]).max())
# 2. Riemann against geom.riemann
import itertools
D = Gm.deriv_arrays(Gm.metric_jets(F, __import__('jets').Jet.var(2, X, N0), N0)[0], N0, 2)
Gi, Gam, Rdn, dGam = Gm.riemann(D[0], D[1], D[2])
Rt = B.riemann(); Rup = Rt.a[0][..., 0, :]                                  # (5,5,5,5,P)
Rdn2 = np.einsum('pra,rbcdp->pabcd', D[0], Rup)
print('Riemann rel diff', np.abs(Rdn2 - Rdn).max() / np.abs(Rdn).max())
# 3. pi^T and pi^E against lvl3b.pi_jets
fl = B.fields(); FT, FC1, FC2 = fl[0], fl[1], fl[2]; FM = fl[3:]
piT = L.lie(FT, B.G)
from jets import Jet
Xj = Jet.var(2, X, N0); gj, bj, E2Wj = Gm.metric_jets(F, Xj, N0); import lemmaF as LF
cj = LF.c_jet(U, N0); one = Jet.const(np.ones(U.shape), N0)
pj = lvl3b.pi_jets(gj, [cj, one, cj * bj, None, None], None, N0)
mx = 0
for (m, n), J in pj.items():
    mx = max(mx, np.abs(J.c.reshape(J.c.shape[0], -1) - piT.a[:, m, n, 0]).max())
print('pi^T vs lvl3b:', mx)
for nm, Fm in zip(('13', '14', '23', '24'), FM):
    piE = L.lie(Fm, B.G)
    worst = 0
    for q in (0, 7, 15, 35):
        p1, p2 = L.P1G[q], L.P2G[q]; h = np.pi / 2
        Zc = [None, None] + lvl3b.E_comp_jets(nm, Xj, p1, p2, N0)
        d3 = [None, None] + lvl3b.E_comp_jets(nm, Xj, p1 + h, p2, N0)
        d4 = [None, None] + lvl3b.E_comp_jets(nm, Xj, p1, p2 + h, N0)
        pjE = lvl3b.pi_jets(gj, Zc, {3: d3, 4: d4}, N0)
        for (m, n), J in pjE.items():
            worst = max(worst, np.abs(J.c.reshape(J.c.shape[0], -1) - piE.a[:, m, n, q]).max())
    print('pi^E%s vs lvl3b (4 phases): %.3e  parity %s' % (nm, worst, piE.par))
# 4. seed: every pi^Z = 0
Fs = S.seed(U, V, X, N0)
Bs = L.Background(Fs, U, X, N0)
for Fz in Bs.fields():
    p = L.lie(Fz, Bs.G)
    print('seed pi^%s max %.2e' % (Fz.name, 0 if p is None else np.abs(p.a[0]).max()))
# 5. |L_T^a pi^T| against the growth file's exact gT_T (grid nodes [3,12,20] x [2,9,16] x [1,4,7])
A = piT; ii = np.ix_([3, 12, 20], [2, 9, 16], [1, 4, 7])
gT = GZ['gT_T']
for a in range(N0):
    nrm = B.norm(A)[0]
    ref = gT[a].reshape(len(GZ['tg']), len(GZ['sg']), len(GZ['xg']))[ii].ravel()
    print('|L_T^%d pi^T| rel diff to growth file: %.2e (max %.3e)' % (a, np.abs(nrm / ref - 1).max(), ref.max()))
    if A.n >= 1:
        A = L.lie(FT, A)
# 6. phase invariance of the quadrature over all words of length s <= 2 and Z
pis = [piT] + [L.lie(Fm, B.G) for Fm in FM]
lev = pis
for s in range(3):
    q2 = 0
    for T_ in lev:
        if T_ is None: continue
        q2 = q2 + B.norm(T_) ** 2 * np.ones((L.NQ, 1))
    q = np.sqrt(q2)
    print('s=%d: quadrature over words and Z: phase spread max (max/min - 1) = %.2e; max value %.3e' % (s, (q.max(0) / q.min(0) - 1).max(), q.max()))
    if s < 2:
        lev = [L.lie(Fz, T_) for T_ in lev if T_ is not None for Fz in fl]
print('total %.1f s' % (time.time() - t0))
