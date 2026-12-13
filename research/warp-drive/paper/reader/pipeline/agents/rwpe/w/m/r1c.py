"""WPE R1c (FLOAT inputs, computed): the rates fitted to the CELLS of a cover, so that the per-cell test of R2 passes on those
cells by construction. The design this package recommends for the proved run (§6): R1 solved on the same cells and the same
enclosures R2 certifies, instead of on node floats.

Cells: the evaluator's grid rectangles clipped to D^kappa (with the column out to u* where the grid stops short), every one
refined uniformly to depth DEPTH (slabg.Cells). Per cell and x piece the provider's upper ends give Mbar (eq:tl5-hf-bn with
eq:tl5-hfxi-recursion, ratetest.mbar) and its lower ends E_o, E_i (clipped at 0); the ray points are lambda_max(D^-1/2 Mbar
D^-1/2), D = E_o + t E_i over the evaluator's 21 slopes, maximised over the pieces. The LP: unknowns the rates at the
evaluator's u- and v-nodes (PL, constant outside, read at tau) and per cell two auxiliaries alpha_l, beta_l with
alpha_l <= a_o(c) at every candidate c of the cell's exact tau1-range (its two ends and the rate nodes inside: the minimum of
a PL function over an interval is attained there), beta_l likewise in tau2, and (alpha_l + kap beta_l, beta_l + kap' alpha_l)
above MARGIN x the inner polygon of the ray points (as margins.tlp). Objective: the evaluator's weights. Then the R2 test is
run on the same cells with the fitted rates (it must pass everywhere; the hat rates of R2 are (1 - t) a, so the LP is solved
for the hat rates and divided by (1 - t) as in build_r1).
usage: r1c.py CASE DEPTH [MARGIN]  -> r1/phi_<case>_c<DEPTH>.npz, m/r1c_<case>_d<DEPTH>.json"""
import sys, json, time, numpy as np
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/m'); sys.path.insert(0, S + '/rwpe/w/r2'); sys.path.insert(0, S + '/rwpe/w/lib')
from stub import provider, MU_EXACT, USTAR
from ratetest import mbar, RateTest
from slabg import grid_cells


def cell_rays(P, C, ids, N, mu, RTS, blk=250):
    names = set(P.names()); out = np.zeros((len(RTS), len(ids)))
    for s0 in range(0, len(ids), blk):
        sub = ids[s0:s0 + blk]; sl = slice(s0, s0 + len(sub))
        Mb = mbar(lambda nm: P.cell(nm, C, sub).hi, N, names, mu)
        Eo = np.concatenate([np.stack([np.maximum(P.cell('Eo_%d' % k, C, sub).lo, 0) for k in range(4)], -1)] * (N + 1), -1)
        Ei = np.concatenate([np.stack([np.maximum(P.cell('Ei_%d' % k, C, sub).lo, 0) for k in range(4)], -1)] * (N + 1), -1)
        for q, t in enumerate(RTS):
            s = 1 / np.sqrt(Eo + t * Ei)
            w = np.linalg.eigvalsh(s[..., :, None] * Mb * s[..., None, :])[..., -1]
            out[q, sl] = np.maximum(w, 0).max(axis=1)
        del Mb, Eo, Ei
    return out


def cands(nodes, lo, hi):
    """interpolation weights [(k, w), ...] of the candidate points of min over [lo, hi] of a PL function on `nodes`
    (constant outside): the two ends and the nodes strictly inside"""
    pts = [lo, hi] + [x for x in nodes if lo < x < hi]
    out = []
    for t in pts:
        k = int(np.clip(np.searchsorted(nodes, t, side='right') - 1, 0, len(nodes) - 2))
        w = float(np.clip((t - nodes[k]) / (nodes[k + 1] - nodes[k]), 0.0, 1.0))
        out.append([(k, 1 - w), (k + 1, w)])
    return out


def lp_cells(arate, ts, T1, T2, uu, vv, kap, kapp, wu, wv):
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    nu, nv, L = len(uu), len(vv), len(T1)
    na = nu + nv                       # auxiliaries: alpha_l at na + 2l, beta_l at na + 2l + 1
    rows, cols, vals, rhs = [], [], [], []; r = 0
    for l in range(L):
        ia, ib = na + 2 * l, na + 2 * l + 1
        for cw in cands(uu, *T1[l]):              # alpha_l - a_o(c) <= 0
            rows.append(r); cols.append(ia); vals.append(1.0)
            for (k, w) in cw: rows.append(r); cols.append(k); vals.append(-w)
            rhs.append(0.0); r += 1
        for cw in cands(vv, *T2[l]):              # beta_l - a_i(d) <= 0
            rows.append(r); cols.append(ib); vals.append(1.0)
            for (k, w) in cw: rows.append(r); cols.append(nu + k); vals.append(-w)
            rhs.append(0.0); r += 1
        A = arate[:, l]; Bv = ts * A
        order = np.argsort(A); A, Bv = A[order], Bv[order]
        pts = [(A[0], Bv[0])]
        for a, b in zip(A[1:], Bv[1:]):
            if b < pts[-1][1] - 1e-15:
                pts.append((a, b))
        # alpha' = alpha + kap beta >= pts[0][0];  beta' = beta + kapp alpha >= pts[-1][1]
        rows += [r, r]; cols += [ia, ib]; vals += [-1.0, -kap]; rhs.append(-pts[0][0]); r += 1
        rows += [r, r]; cols += [ib, ia]; vals += [-1.0, -kapp]; rhs.append(-pts[-1][1]); r += 1
        for (a0, b0), (a1, b1) in zip(pts[:-1], pts[1:]):
            if a1 - a0 < 1e-14:
                continue
            sl = (b1 - b0) / (a1 - a0)            # sl alpha' - beta' <= -b0 + sl a0
            rows += [r, r]; cols += [ia, ib]; vals += [sl - kapp, sl * kap - 1]; rhs.append(-b0 + sl * a0); r += 1
    Aub = csr_matrix((vals, (rows, cols)), shape=(r, na + 2 * L))
    c = np.concatenate([wu, wv, np.zeros(2 * L)])
    res = linprog(c, A_ub=Aub, b_ub=np.array(rhs), bounds=[(0, None)] * (na + 2 * L), method='highs')
    if not res.success:
        raise RuntimeError(res.message)
    return res.x[:nu], res.x[nu:na], r


def main(case, DEPTH, MARGIN):
    t0 = time.process_time()
    P, Z = provider(case)
    N = Z['C'].shape[0] - 1; mu = float(Z['mu'][0]); kap = float(Z['KAP'][0]); uu, vv = Z['uu'], Z['vv']
    t1, t2 = float(Z['t1']), float(Z['t2'])
    T = RateTest(P, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    C, _ = grid_cells(T.dom, uu, vv); ids = list(range(len(C)))
    for d in range(DEPTH):
        nxt = []
        for i in ids:
            nxt.extend(C.children(i) if C.splittable(i) else [i])
        ids = nxt
    T1 = [(float(C.t1[i][0]), float(C.t1[i][1])) for i in ids]; T2 = [(float(C.t2[i][0]), float(C.t2[i][1])) for i in ids]
    t_cells = time.process_time() - t0
    ar = cell_rays(P, C, ids, N, mu, Z['RTS'])
    t_ray = time.process_time() - t0 - t_cells
    wu, wv = Z['wu'] / (1 - t1), Z['wv'] / (1 - t2)
    # the LP is for the hat rates (1 - t) a; the candidate points are floats of the exact tau ends, kap is rounded down in the
    # test, the LP has a feasibility tolerance and the certificate over-reads lambda by up to 3e-7 (V2): a relative 1e-6 on
    # top of MARGIN absorbs all four
    eo, ei, nrows = lp_cells(ar * MARGIN * (1 + 1e-6), Z['RTS'], T1, T2, uu, vv, kap, kap, wu, wv)
    t_lp = time.process_time() - t0 - t_cells - t_ray
    tao, tai = eo / (1 - t1), ei / (1 - t2)
    # R2 on the same cells with the fitted rates
    Pr, _ = provider(case, rates=(uu, tao, vv, tai))
    T2_ = RateTest(Pr, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    r = T2_.test(C, ids)
    t_test = time.process_time() - t0 - t_cells - t_ray - t_lp
    r1 = dict(np.load('%s/rwpe/w/r1/phi_%s_t.npz' % (S, case)))
    P_ = [tuple(p) for p in r1['pairs']]
    k = int(np.argmin([abs(p[0] - t1) + abs(p[1] - t2) for p in P_]))
    base_o, base_i = r1['tao_%d' % k], r1['tai_%d' % k]
    out = dict(r1); out['tao_%d' % k] = tao; out['tai_%d' % k] = tai
    fn = '%s/rwpe/w/r1/phi_%s_c%d.npz' % (S, case, DEPTH)
    np.savez(fn, **out)
    lam = r['lam']
    rec = dict(case=case, depth=DEPTH, margin=MARGIN, n_cells=len(ids), n_rows=int(nrows), pair=[t1, t2],
               test_max=float(lam.max()), test_fail=int(np.sum(lam > 1)), test_q=[float(q) for q in np.quantile(lam, [0.5, 0.9, 0.99])],
               Phi_o_end=float(Z['wu'] @ tao), Phi_i_end=float(Z['wv'] @ tai), Phi_o_end_t=float(Z['wu'] @ base_o), Phi_i_end_t=float(Z['wv'] @ base_i),
               ratio_o=[float(np.min(tao / np.maximum(base_o, 1e-300))), float(np.max(tao / np.maximum(base_o, 1e-300)))],
               ratio_i=[float(np.min(tai / np.maximum(base_i, 1e-300))), float(np.max(tai / np.maximum(base_i, 1e-300)))],
               tao=tao.tolist(), tai=tai.tolist(), cpu=dict(cells=t_cells, rays=t_ray, lp=t_lp, test=t_test, total=time.process_time() - t0), file=fn)
    json.dump(rec, open('%s/rwpe/w/m/r1c_%s_d%d.json' % (S, case, DEPTH), 'w'), indent=0)
    print(case, 'depth', DEPTH, 'cells', len(ids), 'rows', nrows, '| R2 on these cells: max lam %.6f, %d fail | Phi_end c: %.5f %.5f  R1t: %.5f %.5f' % (
        rec['test_max'], rec['test_fail'], rec['Phi_o_end'], rec['Phi_i_end'], rec['Phi_o_end_t'], rec['Phi_i_end_t']),
        'ratio_o', np.round(rec['ratio_o'], 4).tolist(), 'ratio_i', np.round(rec['ratio_i'], 4).tolist(), 'cpu', {k_: round(v_, 1) for k_, v_ in rec['cpu'].items()}, flush=True)


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else 1.0)
