"""WPE R1m (FLOAT, computed): tau-rates with a margin that holds BETWEEN the evaluator's nodes, as far as the FLOAT stub can say.

margins.tlp fits the rates to eq:tl5-hf-admissible at the evaluator's nodes only; R2's cells need the condition at every point
of D^kappa. Here the constraint points are SUB x SUB points per grid rectangle of the evaluator's (u, v) grid (its nodes among
them), clipped to D^kappa, plus the strip between the last u node and u* (where the stub continues the data constantly: not a
reading of anything). At each constraint point the stub's multilinear interpolants (r2/stub.py, the same inputs R2 reads) give
B_N per x node (by eq:tl5-hf-bn and eq:tl5-hfxi-recursion, r2/ratetest.mbar); the boundary of the admissible set along the
rays a_i = t a_o is lambda_max(D^-1/2 B_N D^-1/2), D = Eo + t Ei, maximised over x; the LP of margins.tlp (rates PL on the
evaluator's u- and v-nodes, read at tau, with the tilt) is solved with the ray points multiplied by MARGIN.
usage: r1m.py CASE [SUB] [MARGIN]  -> r1/phi_<case>_m<SUB>_<MARGIN>.npz (chosen pair only, in the WPE_PHI format with every
pair index pointing at it is NOT done: the file holds the chosen pair; other pairs keep the 't' rates) and m/r1m_<case>.json"""
import sys, json, time, numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/m'); sys.path.insert(0, S + '/rwpe/w/r2'); sys.path.insert(0, S + '/rwpe/w/lib')
from wpelib import load, VSTAR
from stub import provider
from ratetest import mbar


def interp_points(P, pu, pv):
    """bilinear interpolants of every stub array at the points (pu, pv): name -> (npts, nx); clamped outside the grid"""
    uu, vv = P.uu, P.vv
    i = np.clip(np.searchsorted(uu, pu, side='right') - 1, 0, len(uu) - 2); wu = np.clip((pu - uu[i]) / (uu[i + 1] - uu[i]), 0, 1)
    j = np.clip(np.searchsorted(vv, pv, side='right') - 1, 0, len(vv) - 2); wv = np.clip((pv - vv[j]) / (vv[j + 1] - vv[j]), 0, 1)
    out = {}
    for k, a in P.A.items():
        out[k] = ((1 - wu) * (1 - wv))[:, None] * a[i, j] + (wu * (1 - wv))[:, None] * a[i + 1, j] \
            + ((1 - wu) * wv)[:, None] * a[i, j + 1] + (wu * wv)[:, None] * a[i + 1, j + 1]
    return out


def ray_points(P, pu, pv, N, mu, RTS, blk=400):
    """arate[t, p] = max over x of lambda_max(D^-1/2 Mbar D^-1/2), D = Eo + t Ei (the evaluator's ray_rates on the stub)"""
    names = set(P.names()); out = np.zeros((len(RTS), len(pu)))
    for s0 in range(0, len(pu), blk):
        sl = slice(s0, min(len(pu), s0 + blk))
        A = interp_points(P, pu[sl], pv[sl])
        Mb = mbar(lambda nm: A[nm], N, names, mu)                                   # (n, nx, 4N+4, 4N+4)
        Eo = np.concatenate([np.stack([A['Eo_%d' % k] for k in range(4)], -1)] * (N + 1), -1)
        Ei = np.concatenate([np.stack([A['Ei_%d' % k] for k in range(4)], -1)] * (N + 1), -1)
        for q, t in enumerate(RTS):
            s = 1 / np.sqrt(Eo + t * Ei)
            w = np.linalg.eigvalsh(s[..., :, None] * Mb * s[..., None, :])[..., -1]
            out[q, sl] = np.maximum(w, 0).max(axis=1)
        del Mb, Eo, Ei, A
    return out


def tlp_pts(arate, ts, pu, pv, uu, vv, kap, kapp, wu, wv):
    """margins.tlp with the constraint points (pu, pv) separate from the rate nodes (uu, vv)"""
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    nu, nv = len(uu), len(vv)
    def weights(nodes, tau):
        k = int(np.clip(np.searchsorted(nodes, tau, side='right') - 1, 0, len(nodes) - 2))
        w = float(np.clip((tau - nodes[k]) / (nodes[k + 1] - nodes[k]), 0.0, 1.0))
        return [(k, 1 - w), (k + 1, w)]
    rows, cols, vals, rhs = [], [], [], []; r = 0
    for p in range(len(pu)):
        t1 = pu[p] + kapp * (pv[p] - 0.5); t2 = pv[p] + kap * (pu[p] + 10)
        wo = weights(uu, t1); wi = weights(vv, t2)
        A = arate[:, p]; Bv = ts * A
        order = np.argsort(A); A, Bv = A[order], Bv[order]
        pts = [(A[0], Bv[0])]
        for a, b in zip(A[1:], Bv[1:]):
            if b < pts[-1][1] - 1e-15:
                pts.append((a, b))
        for (k, w) in wo: rows.append(r); cols.append(k); vals.append(-w)
        for (k, w) in wi: rows.append(r); cols.append(nu + k); vals.append(-kap * w)
        rhs.append(-pts[0][0]); r += 1
        for (k, w) in wi: rows.append(r); cols.append(nu + k); vals.append(-w)
        for (k, w) in wo: rows.append(r); cols.append(k); vals.append(-kapp * w)
        rhs.append(-pts[-1][1]); r += 1
        for (a0, b0), (a1, b1) in zip(pts[:-1], pts[1:]):
            if a1 - a0 < 1e-14:
                continue
            sl = (b1 - b0) / (a1 - a0)
            for (k, w) in wo: rows.append(r); cols.append(k); vals.append((sl - kapp) * w)
            for (k, w) in wi: rows.append(r); cols.append(nu + k); vals.append((sl * kap - 1) * w)
            rhs.append(-b0 + sl * a0); r += 1
    Aub = csr_matrix((vals, (rows, cols)), shape=(r, nu + nv))
    res = linprog(np.concatenate([wu, wv]), A_ub=Aub, b_ub=np.array(rhs), bounds=[(0, None)] * (nu + nv), method='highs')
    if not res.success:
        raise RuntimeError(res.message)
    return res.x[:nu], res.x[nu:], r


def points(Z, SUB):
    uu, vv = Z['uu'], Z['vv']; ust = float(Z['ust'][0]); kap = float(Z['KAP'][0])
    us = np.unique(np.concatenate([uu[i] + (uu[i + 1] - uu[i]) * np.arange(SUB) / SUB for i in range(len(uu) - 1)] + [uu[-1:]]))
    if ust > uu[-1] + 1e-12:                      # the strip beyond the last u node, at the same spacing (stub: clamped)
        h = (uu[-1] - uu[-2]) / SUB; us = np.concatenate([us, np.arange(uu[-1] + h, ust + 1e-12, h), [ust]])
    vs = np.unique(np.concatenate([vv[j] + (vv[j + 1] - vv[j]) * np.arange(SUB) / SUB for j in range(len(vv) - 1)] + [vv[-1:]]))
    U, V = np.meshgrid(np.unique(us), vs, indexing='ij'); U = U.ravel(); V = V.ravel()
    t1 = U + kap * (V - 0.5); t2 = V + kap * (U + 10)
    ins = (t1 <= ust + 1e-12) & (t2 <= VSTAR + 1e-12)
    return U[ins], V[ins]


def main(case, SUB, MARGIN):
    t0 = time.process_time()
    P, Z = provider(case)
    N = Z['C'].shape[0] - 1; mu = float(Z['mu'][0]); kap = float(Z['KAP'][0]); uu, vv = Z['uu'], Z['vv']
    t1, t2 = float(Z['t1']), float(Z['t2'])
    pu, pv = points(Z, SUB)
    ar = ray_points(P, pu, pv, N, mu, Z['RTS'])
    t_ray = time.process_time() - t0
    # the LP's weights as margins.tlp / build_r1 use for the chosen pair (t1 != t2)
    wu, wv = Z['wu'] / (1 - t1), Z['wv'] / (1 - t2)
    eo, ei, nrows = tlp_pts(ar * MARGIN, Z['RTS'], pu, pv, uu, vv, kap, kap, wu, wv)
    tao, tai = eo / (1 - t1), ei / (1 - t2)
    r1 = dict(np.load('%s/rwpe/w/r1/phi_%s_t.npz' % (S, case)))
    P_ = [tuple(p) for p in r1['pairs']]
    k = int(np.argmin([abs(p[0] - t1) + abs(p[1] - t2) for p in P_]))
    base_o, base_i = r1['tao_%d' % k], r1['tai_%d' % k]
    out = dict(r1); out['tao_%d' % k] = tao; out['tai_%d' % k] = tai
    fn = '%s/rwpe/w/r1/phi_%s_m%d_%g.npz' % (S, case, SUB, MARGIN)
    np.savez(fn, **out)
    rec = dict(case=case, sub=SUB, margin=MARGIN, n_points=int(len(pu)), n_rows=int(nrows), pair=[t1, t2], pair_index=k,
               Phi_o_end=float(Z['wu'] @ tao), Phi_i_end=float(Z['wv'] @ tai), Phi_o_end_t=float(Z['wu'] @ base_o), Phi_i_end_t=float(Z['wv'] @ base_i),
               ratio_o=[float(np.min(tao / np.maximum(base_o, 1e-300))), float(np.max(tao / np.maximum(base_o, 1e-300)))],
               ratio_i=[float(np.min(tai / np.maximum(base_i, 1e-300))), float(np.max(tai / np.maximum(base_i, 1e-300)))],
               tao=tao.tolist(), tai=tai.tolist(), cpu_ray_s=t_ray, cpu_s=time.process_time() - t0, file=fn)
    json.dump(rec, open('%s/rwpe/w/m/r1m_%s_m%d_%g.json' % (S, case, SUB, MARGIN), 'w'), indent=0)
    print(case, 'SUB', SUB, 'MARGIN', MARGIN, 'points', len(pu), 'rows', nrows, 'Phi_end (wu.a_o, wv.a_i) m: %.5f %.5f | t: %.5f %.5f' % (
        rec['Phi_o_end'], rec['Phi_i_end'], rec['Phi_o_end_t'], rec['Phi_i_end_t']), 'ratio_o', np.round(rec['ratio_o'], 4).tolist(),
        'ratio_i', np.round(rec['ratio_i'], 4).tolist(), 'cpu ray %.1f total %.1f' % (t_ray, rec['cpu_s']), flush=True)


if __name__ == '__main__':
    case = sys.argv[1]; SUB = int(sys.argv[2]) if len(sys.argv) > 2 else 4; MARGIN = float(sys.argv[3]) if len(sys.argv) > 3 else 1.01
    main(case, SUB, MARGIN)
