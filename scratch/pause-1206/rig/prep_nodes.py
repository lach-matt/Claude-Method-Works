"""RIG-S1 (computed): the per-node data levelS.py reads, on another node set (RIG_GRID): G0b's careful per-letter
commutator data (lvl3b.commutator_data_b, as g0/final3.py built cdb_sN.npz) and G0c's exact per-letter same-level norms
(g0c/exactm.py, the same code with the node set as an argument).  Resumable per block of t-nodes.
usage: prep_nodes.py SEED DIR [BLOCK]   (DIR/grid.npz holds tg, sg, xg); writes DIR/parts/*, then DIR/cdb_sN.npz and
DIR/exactm_sN.npz when every block is done"""
import sys, os, time, numpy as np
sys.path.insert(0, '../g0')
import sources as S, geom as Gm, lemmaF as LF, killing as K, lvl3b
from jets import Jet

seed = int(sys.argv[1]); D_ = sys.argv[2]; BLK = int(sys.argv[3]) if len(sys.argv) > 3 else 4
APP = {1: '../g0/appC_R528_264_40_48.npz', 2: '../g0/appC2_R528_264_40_48.npz'}[seed]
G = np.load(D_ + '/grid.npz'); tg, sg, xg = G['tg'], G['sg'], G['xg']
Zc = np.load(APP); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
os.makedirs(D_ + '/parts', exist_ok=True)
eta = np.diag(Gm.ETA)
NPH_ = int(os.environ.get('RIG_PH', '0'))                     # 0: G0b's two phases (cdb) and G0c's three (exactm); n: n x n on [0, pi/4]^2
PHC = ((0.0, 0.0), (np.pi / 4, np.pi / 4)) if NPH_ == 0 else tuple((a, b) for a in np.linspace(0, np.pi / 4, NPH_) for b in np.linspace(0, np.pi / 4, NPH_))
PHE = ((0.0, 0.0), (np.pi / 4, np.pi / 4), (0.3, 1.1)) if NPH_ == 0 else PHC


def exactm_block(F, U, V, X):
    F = {k: J.trunc(2) for k, J in F.items()}
    Xj = Jet.var(2, X, 2); gj, bj, E2Wj = Gm.metric_jets(F, Xj, 2); cj = LF.c_jet(U, 2)
    D = Gm.deriv_arrays(gj, 2, 1)
    npts = U.size
    cf, bf, Ef = cj.val.ravel(), bj.val.ravel(), E2Wj.val.ravel()
    Xv = np.zeros((npts, 5)); dX = np.zeros((npts, 5, 5)); Xv[:, 0] = cf; Xv[:, 1] = 1; Xv[:, 2] = (cj * bj).val.ravel()
    for k in range(3):
        dX[:, k, 0] = cj.d(k).val.ravel(); dX[:, k, 2] = (cj * bj).d(k).val.ravel()
    out = {k: np.zeros(npts) for k in ('mfull', 'mp', 'mm', 'mpar', 'pi11')}
    ch_ = 4000
    for s0 in range(0, npts, ch_):
        sl = slice(s0, min(npts, s0 + ch_)); n = sl.stop - sl.start
        Gg, dG = D[0][sl], D[1][sl]
        E, nX = Gm.frame(Gg, cf[sl], bf[sl], Ef[sl])
        Gi, Gam, low = Gm.christoffel(Gg, dG)
        nab = dX[sl] + np.einsum('prmc,pc->pmr', Gam, Xv[sl]); nd = np.einsum('pmr,prs->pms', nab, Gg)
        piT = Gm.to_frame2(nd + nd.transpose(0, 2, 1), E)
        for ph in PHE:
            PE = K.pi_E(Gg, dG, E, X.ravel()[sl], *ph)
            names = ['12', '34', '13', '14', '23', '24']
            pis = np.stack([piT] + [PE[nm] for nm in names], 1)
            vecs = np.stack([PE[nm + '_vec'][:, 2:] for nm in names], 1)
            Mjl = np.einsum('pij,pik->pjk', vecs, vecs)
            cab = np.linalg.solve(Mjl, vecs.transpose(0, 2, 1))
            coef = np.zeros((n, 7, 5, 5, 5)); iT = 1 / nX
            for A in range(5):
                for B in range(5):
                    if A != 1 and B != 1:
                        if B == 0:
                            coef[:, 0, A, B, A] += iT
                        else:
                            coef[:, 1:, A, B, A] += cab[:, B - 2]
                    elif A != 1 or B != 1:
                        o = A if B == 1 else B
                        if o == 0:
                            coef[:, 0, A, B, 1] += iT
                        else:
                            coef[:, 1:, A, B, 1] += cab[:, o - 2]
                    else:
                        coef[:, 0, 1, 1, 0] += iT
                        for jj in range(3):
                            coef[:, 1:, 1, 1, jj + 2] -= cab[:, jj]
            piU = pis * eta[None, None, :, None] * eta[None, None, None, :]
            m = np.einsum('pWAB,pZABa->pWZa', piU, coef)
            mf = np.linalg.norm(m.reshape(n, 7, 35), 2, axis=(1, 2))
            mp = np.linalg.norm(((m[..., 0] + m[..., 1]) / 2).reshape(n, 7, 7), 2, axis=(1, 2))
            mm = np.linalg.norm(((m[..., 0] - m[..., 1]) / 2).reshape(n, 7, 7), 2, axis=(1, 2))
            mpar = np.linalg.norm(m[..., 2:].reshape(n, 7, 21), 2, axis=(1, 2))
            p11 = np.sqrt(np.sum(pis[:, :, 1, 1] ** 2, axis=1))
            for k, val in (('mfull', mf), ('mp', mp), ('mm', mm), ('mpar', mpar), ('pi11', p11)):
                out[k][sl] = np.maximum(out[k][sl], val)
    return out


t0 = time.time()
blocks = [list(range(i, min(len(tg), i + BLK))) for i in range(0, len(tg), BLK)]
B0_ = int(sys.argv[4]) if len(sys.argv) > 4 else 0; B1_ = int(sys.argv[5]) if len(sys.argv) > 5 else len(blocks)
for bi, its in enumerate(blocks):
    if not (B0_ <= bi < B1_):
        continue
    fn = '%s/parts/s%d_b%03d.npz' % (D_, seed, bi)
    if os.path.exists(fn):
        continue
    F, U, V, X = S.approx_from_cheb({k: Zc[k] for k in Zc.files}, ch, tg[its], sg, xg, 3)
    cdb = lvl3b.commutator_data_b(F, U, V, X, phases=PHC)
    em = exactm_block(F, U, V, X)
    np.savez_compressed(fn, **{'c_' + k: v for k, v in cdb.items()}, **{'e_' + k: v for k, v in em.items()})
    print('[s%d] block %d/%d (t %d..%d) %.0f s' % (seed, bi + 1, len(blocks), its[0], its[-1], time.time() - t0), flush=True)
if all(os.path.exists('%s/parts/s%d_b%03d.npz' % (D_, seed, bi)) for bi in range(len(blocks))):
    P = [np.load('%s/parts/s%d_b%03d.npz' % (D_, seed, bi)) for bi in range(len(blocks))]
    cdb = {k[2:]: np.concatenate([p[k] for p in P]) for k in P[0].files if k.startswith('c_')}
    em = {k[2:]: np.concatenate([p[k] for p in P]) for k in P[0].files if k.startswith('e_')}
    np.savez('%s/cdb_s%d.npz' % (D_, seed), **cdb); np.savez('%s/exactm_s%d.npz' % (D_, seed), **em)
    print('[s%d] assembled cdb and exactm: %d nodes' % (seed, len(cdb['cs'])), flush=True)
