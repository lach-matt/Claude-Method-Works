"""G0c (computed): the exact per-letter same-level map m[W, Z, A'] (multnorm.py) at every node of the 48 x 37 x 15 grid,
and its norms restricted to the components of P-HF's def:tl5-hf-blocks: + (D_0 = D_1 = w/2), - (D_0 = -D_1 = w/2),
par (directions 2-4); also the full norm and |pi_11| in quadrature over the letters.  Sup over three phases of phi.
usage: exactm.py SEED"""
import sys, numpy as np
sys.path.insert(0, '../g0')
import sources as S, evalapp as EA, geom as Gm, lemmaF as LF, killing as K
from jets import Jet
seed = int(sys.argv[1]); APP = {1: '../g0/appC_R528_264_40_48.npz', 2: '../g0/appC2_R528_264_40_48.npz'}[seed]
Z = np.load(APP); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, EA.nodes(48), EA.nodes(37), EA.gauss(15), 2)
Xj = Jet.var(2, X, 2); gj, bj, E2Wj = Gm.metric_jets(F, Xj, 2); cj = LF.c_jet(U, 2)
D = Gm.deriv_arrays(gj, 2, 1)
npts = U.size; eta = np.diag(Gm.ETA)
cf, bf, Ef = cj.val.ravel(), bj.val.ravel(), E2Wj.val.ravel()
Xv = np.zeros((npts, 5)); dX = np.zeros((npts, 5, 5)); Xv[:, 0] = cf; Xv[:, 1] = 1; Xv[:, 2] = (cj * bj).val.ravel()
for k in range(3):
    dX[:, k, 0] = cj.d(k).val.ravel(); dX[:, k, 2] = (cj * bj).d(k).val.ravel()
out = {k: np.zeros(npts) for k in ('mfull', 'mp', 'mm', 'mpar', 'pi11')}
ch_ = 4000
for s0 in range(0, npts, ch_):
    sl = slice(s0, min(npts, s0 + ch_)); n = sl.stop - sl.start
    G, dG = D[0][sl], D[1][sl]
    E, nX = Gm.frame(G, cf[sl], bf[sl], Ef[sl])
    Gi, Gam, low = Gm.christoffel(G, dG)
    nab = dX[sl] + np.einsum('prmc,pc->pmr', Gam, Xv[sl]); nd = np.einsum('pmr,prs->pms', nab, G)
    piT = Gm.to_frame2(nd + nd.transpose(0, 2, 1), E)
    for ph in ((0.0, 0.0), (np.pi / 4, np.pi / 4), (0.3, 1.1)):
        PE = K.pi_E(G, dG, E, X.ravel()[sl], *ph)
        names = ['12', '34', '13', '14', '23', '24']
        pis = np.stack([piT] + [PE[nm] for nm in names], 1)                       # (n, 7, 5, 5)
        vecs = np.stack([PE[nm + '_vec'][:, 2:] for nm in names], 1)              # (n, 6, 3)
        Mjl = np.einsum('pij,pik->pjk', vecs, vecs)
        cab = np.linalg.solve(Mjl, vecs.transpose(0, 2, 1))                        # (n, 3, 6)
        coef = np.zeros((n, 7, 5, 5, 5)); iT = 1 / nX
        for A in range(5):
            for B in range(5):
                if A != 1 and B != 1:
                    if B == 0:
                        coef[:, 0, A, B, A] += iT
                    else:
                        coef[:, 1:, A, B, A] += cab[:, B - 2]
                elif A != 1 or B != 1:
                    o = A if B == 1 else B                                         # D^2(A,1) = D^2(1,A), D^2(1,B)
                    if o == 0:
                        coef[:, 0, A, B, 1] += iT
                    else:
                        coef[:, 1:, A, B, 1] += cab[:, o - 2]
                else:
                    coef[:, 0, 1, 1, 0] += iT
                    for jj in range(3):
                        coef[:, 1:, 1, 1, jj + 2] -= cab[:, jj]
        piU = pis * eta[None, None, :, None] * eta[None, None, None, :]
        m = np.einsum('pWAB,pZABa->pWZa', piU, coef)                               # (n, 7, 7, 5)
        mf = np.linalg.norm(m.reshape(n, 7, 35), 2, axis=(1, 2))
        mp = np.linalg.norm(((m[..., 0] + m[..., 1]) / 2).reshape(n, 7, 7), 2, axis=(1, 2))
        mm = np.linalg.norm(((m[..., 0] - m[..., 1]) / 2).reshape(n, 7, 7), 2, axis=(1, 2))
        mpar = np.linalg.norm(m[..., 2:].reshape(n, 7, 21), 2, axis=(1, 2))
        p11 = np.sqrt(np.sum(pis[:, :, 1, 1] ** 2, axis=1))
        for k, val in (('mfull', mf), ('mp', mp), ('mm', mm), ('mpar', mpar), ('pi11', p11)):
            out[k][sl] = np.maximum(out[k][sl], val)
cdb = dict(np.load('../g0/cdb_s%d.npz' % seed))
r = out['mfull'] / cdb['cs']
print('seed %d: |m| / cs: median %.2f, at max cs %.2f, max %.2f; m+ m- mpar (max) %.2f %.2f %.2f; cs max %.2f; pi11/pitot median %.2f'
      % (seed, np.median(r), r[np.argmax(cdb['cs'])], r.max(), out['mp'].max(), out['mm'].max(), out['mpar'].max(), cdb['cs'].max(), np.median(out['pi11'] / np.maximum(cdb['pitot'], 1e-30))))
np.savez('exactm_s%d.npz' % seed, **out)
