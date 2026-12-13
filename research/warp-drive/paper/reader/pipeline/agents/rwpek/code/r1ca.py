"""WPE-K R1ca: WPE's R1c (S/wpe/m/r1c.py) on an ADAPTIVE cover, with arbitrary knots and the kappa switch.  FLOAT inputs
(the stub); the rates are exact rationals of the LP's floats and R2 (ratetest.RateTest.test, R-WPE's fixed per-cell test,
exact rate minimum, outward rounding) is run on every leaf of the final cover with them.

Round r: the cells are the current leaves.  LP (lp_cells, row for row WPE's r1c.lp_cells when the knots are the evaluator's
nodes): unknowns the rates at the knots and per cell alpha_l <= a_o at every candidate point of the cell's tau1-range (its ends
and the knots inside), beta_l likewise, and (alpha_l + kap beta_l, beta_l + kap' alpha_l) above MARGIN (1 + 1e-6) x the inner
polygon of the cell's ray points.  Then the leaves whose rows carry a nonzero dual (--split dual), or whose R2 lam exceeds
1 - delta (--split lam), are split into their four children (slabg.Cells.children) while their depth is below dmax.  Every child's
constraint rows are implied by its parent's (child box inside the parent box, so the corner enclosures of the multilinear stub
are inside the parent's, and the child's tau-ranges inside the parent's), so the LP's feasible set only grows and its value
only falls from round to round.  Stop when no leaf is split, or after --rounds rounds.

usage: r1ca.py CASE [--d0 1] [--dmax 3] [--split dual|lam|both] [--delta 0.01] [--margin 1.0] [--knots n|m|c]
                    [--kap 1/100,1/100] [--rounds 40] [--rtol 1e-4] [--tag T]
With --dmax equal to --d0 there is no splitting: R1c at uniform depth d0 (reproduces WPE's r1/phi_<case>_c<d0>.npz, selftest).
Writes r/r1ca_<case>_<tag>.npz (ko, ao, ki, ai and the leaves' boxes) and out/r1ca_<case>_<tag>.json."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
import argparse
import ratetest
from ratetest import mbar, RateTest
from slabg import grid_cells


def cell_rays(P, C, ids, N, mu, RTS, blk=250, cuts=False):
    """as WPE's r1c.cell_rays: per cell, max over the x pieces of lambda_max(D^-1/2 Mbar D^-1/2), D = E_o,lo + t E_i,lo;
    with cuts, also the supporting cuts of wk.rays_cuts (returns (rays, cuts))"""
    names = set(P.names()); out = np.zeros((len(RTS), len(ids))); CU = np.zeros((len(RTS), len(ids), 3)) if cuts else None
    for s0 in range(0, len(ids), blk):
        sub = ids[s0:s0 + blk]; sl = slice(s0, s0 + len(sub))
        Mb = mbar(lambda nm: P.cell(nm, C, sub).hi, N, names, mu)
        Eo = np.concatenate([np.stack([np.maximum(P.cell('Eo_%d' % k, C, sub).lo, 0) for k in range(4)], -1)] * (N + 1), -1)
        Ei = np.concatenate([np.stack([np.maximum(P.cell('Ei_%d' % k, C, sub).lo, 0) for k in range(4)], -1)] * (N + 1), -1)
        if cuts:
            out[:, sl], CU[:, sl] = rays_cuts(Mb, Eo, Ei, RTS)
        else:
            for q, t in enumerate(RTS):
                s = 1 / np.sqrt(Eo + t * Ei)
                w = np.linalg.eigvalsh(s[..., :, None] * Mb * s[..., None, :])[..., -1]
                out[q, sl] = np.maximum(w, 0).max(axis=1)
        del Mb, Eo, Ei
    return (out, CU) if cuts else out


def cands(nodes, lo, hi):
    pts = [lo, hi] + [x for x in nodes if lo < x < hi]
    out = []
    for t in pts:
        k = int(np.clip(np.searchsorted(nodes, t, side='right') - 1, 0, len(nodes) - 2))
        w = float(np.clip((t - nodes[k]) / (nodes[k + 1] - nodes[k]), 0.0, 1.0))
        out.append([(k, 1 - w), (k + 1, w)])
    return out


def lp_cells(arate, ts, T1, T2, ko, ki, kap, kapp, co, ci, poly='inner', cuts=None):
    """WPE's r1c.lp_cells with knots (ko, ki) in place of (uu, vv) and kappa' separate; returns (a_o, a_i, nrows, rowcell, res):
    rowcell[r] = the cell of row r (-1 for none)"""
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    nu, nv, L = len(ko), len(ki), len(T1)
    na = nu + nv
    rows, cols, vals, rhs, rc = [], [], [], [], []; r = 0
    for l in range(L):
        ia, ib = na + 2 * l, na + 2 * l + 1
        for cw in cands(ko, *T1[l]):
            rows.append(r); cols.append(ia); vals.append(1.0)
            for (k, w) in cw: rows.append(r); cols.append(k); vals.append(-w)
            rhs.append(0.0); rc.append(l); r += 1
        for cw in cands(ki, *T2[l]):
            rows.append(r); cols.append(ib); vals.append(1.0)
            for (k, w) in cw: rows.append(r); cols.append(nu + k); vals.append(-w)
            rhs.append(0.0); rc.append(l); r += 1
        if poly == 'tangent':
            for (cfo, cfi, b) in tangent_rows(cuts[:, l], kap, kapp):
                rows += [r, r]; cols += [ia, ib]; vals += [cfo, cfi]; rhs.append(b); rc.append(l); r += 1
            continue
        if poly == 'inner':
            A = arate[:, l]; Bv = ts * A
            order = np.argsort(A); A, Bv = A[order], Bv[order]
            pts = [(A[0], Bv[0])]
            for a, b in zip(A[1:], Bv[1:]):
                if b < pts[-1][1] - 1e-15:
                    pts.append((a, b))
        else:
            # WPE-K: the outer polygon (wk.outer_vertices): every rate passing R2 on the cell satisfies these rows
            pts = outer_vertices(arate[:, l], ts)
            if not pts:
                continue
        rows += [r, r]; cols += [ia, ib]; vals += [-1.0, -kap]; rhs.append(-pts[0][0]); rc.append(l); r += 1
        rows += [r, r]; cols += [ib, ia]; vals += [-1.0, -kapp]; rhs.append(-pts[-1][1]); rc.append(l); r += 1
        for (a0, b0), (a1, b1) in zip(pts[:-1], pts[1:]):
            if a1 - a0 < 1e-14:
                continue
            sl = (b1 - b0) / (a1 - a0)
            rows += [r, r]; cols += [ia, ib]; vals += [sl - kapp, sl * kap - 1]; rhs.append(-b0 + sl * a0); rc.append(l); r += 1
    Aub = csr_matrix((vals, (rows, cols)), shape=(r, na + 2 * L))
    c = np.concatenate([co, ci, np.zeros(2 * L)])
    res = linprog(c, A_ub=Aub, b_ub=np.array(rhs), bounds=[(0, None)] * (na + 2 * L), method='highs')
    if not res.success:
        raise RuntimeError(res.message)
    return res.x[:nu], res.x[nu:na], r, np.array(rc), res


def knots_for(Z, how, kap, kapp):
    from cand import make_knots
    return make_knots(Z, how, kap, kapp)


def run(case, d0=1, dmax=3, split='dual', delta=0.01, margin=1.0, knots='n', kap=Fr(1, 100), kapp=Fr(1, 100), rounds=40, rtol=1e-4,
        tag=None, write=True, maxleaves=28000, verbose=True, outer=False):
    T0 = time.process_time()
    ratetest.set_kappa(kap, kapp)
    kapf, kappf = float(kap), float(kapp)
    P, Z = provider(case)
    N = Z['C'].shape[0] - 1; mu = float(Z['mu'][0]); uu, vv = Z['uu'], Z['vv']
    t1, t2 = float(Z['t1']), float(Z['t2'])
    ko, ki = knots_for(Z, knots, kapf, kappf)
    nodes = (len(ko) == len(uu) and np.array_equal(ko, uu) and len(ki) == len(vv) and np.array_equal(ki, vv))
    if nodes:
        co, ci = Z['wu'] / (1 - t1), Z['wv'] / (1 - t2)                      # WPE's weights (bitwise reproduction)
    else:
        co, ci = int_weights(ko, -10.0, float(uu[-1])) / (1 - t1), int_weights(ki, 0.5, VSTAR) / (1 - t2)
    T = RateTest(P, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    C, _ = grid_cells(T.dom, uu, vv); leaves = list(range(len(C)))
    for d in range(d0):
        nxt = []
        for i in leaves:
            nxt.extend(C.children(i) if C.splittable(i) else [i])
        leaves = nxt
    RAY = {}
    hist = []; prev = None; cpu = dict(rays=0.0, lp=0.0, test=0.0)
    for rnd in range(rounds):
        new = [i for i in leaves if i not in RAY]
        t_ = time.process_time()
        if new:
            ar = cell_rays(P, C, new, N, mu, Z['RTS'])
            for k, i in enumerate(new):
                RAY[i] = ar[:, k]
        cpu['rays'] += time.process_time() - t_
        t_ = time.process_time()
        arate = np.stack([RAY[i] for i in leaves], 1)
        T1 = [(float(C.t1[i][0]), float(C.t1[i][1])) for i in leaves]; T2 = [(float(C.t2[i][0]), float(C.t2[i][1])) for i in leaves]
        eo, ei, nrows, rc, res = lp_cells(arate * margin * (1 + 1e-6), Z['RTS'], T1, T2, ko, ki, kapf, kappf, co, ci)
        cpu['lp'] += time.process_time() - t_
        tao, tai = eo / (1 - t1), ei / (1 - t2)
        t_ = time.process_time()
        Pr, _ = provider(case, rates=(ko, tao, ki, tai), Z=Z)
        Tr = RateTest(Pr, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
        lam = Tr.test(C, leaves)['lam']
        cpu['test'] += time.process_time() - t_
        dual = np.zeros(len(leaves))
        mg = np.abs(res.ineqlin.marginals)
        np.add.at(dual, rc[rc >= 0], mg[rc >= 0])
        pe = phi_ends(Z, ko, tao, ki, tai)
        depth = np.array([C.depth[i] for i in leaves])
        st = dict(round=rnd, leaves=len(leaves), rows=int(nrows), obj=float(res.fun), Phi_o=pe[0], Phi_i=pe[1], Phi=pe[0] + pe[1],
                  lam_max=float(lam.max()), fail=int(np.sum(lam > 1)), n_dual=int(np.sum(dual > 1e-12 * max(dual.max(), 1e-300))),
                  depth_hist=np.bincount(depth).tolist(), cpu=time.process_time() - T0, VmHWM=hwm())
        hist.append(st)
        if verbose:
            print('%s r%2d leaves %6d rows %7d | Phi %.4f + %.4f = %.4f | R2 max lam %.6f fail %d | dual cells %d | depths %s | cpu %.0f VmHWM %d' % (
                case, rnd, len(leaves), nrows, pe[0], pe[1], pe[0] + pe[1], st['lam_max'], st['fail'], st['n_dual'], st['depth_hist'], st['cpu'], st['VmHWM']), flush=True)
        if prev is not None and prev - res.fun < rtol * res.fun and rnd > 0:
            break
        prev = res.fun
        if rnd == rounds - 1:
            break
        sel = np.zeros(len(leaves), bool)
        if split in ('dual', 'both'):
            sel |= dual > 1e-12 * max(dual.max(), 1e-300)
        if split in ('lam', 'both'):
            sel |= lam > 1 - delta
        sel &= depth < dmax
        if not sel.any() or len(leaves) + 3 * sel.sum() > maxleaves:
            break
        from r2cover import kids                      # Cells.children, or a split along one side for the width-2e-15 slivers
        nxt = []
        for k, i in enumerate(leaves):
            ch = kids(C, i) if sel[k] else []
            nxt.extend(ch if ch else [i])
        leaves = nxt
    low = None
    if outer:
        # the lower bound on this cover: the LP with the tangent cuts (or the outer polygons) and no margin
        t_ = time.process_time()
        if outer == 'polygon':
            eo_, ei_, nr_, _, res_ = lp_cells(arate, Z['RTS'], T1, T2, ko, ki, kapf, kappf, co, ci, poly='outer')
        else:
            _, CU = cell_rays(P, C, leaves, N, mu, Z['RTS'], cuts=True)
            eo_, ei_, nr_, _, res_ = lp_cells(arate, Z['RTS'], T1, T2, ko, ki, kapf, kappf, co, ci, poly='tangent', cuts=CU)
        low = dict(obj=float(res_.fun), rows=int(nr_), cpu=time.process_time() - t_)
        if verbose:
            print('%s outer-polygon LP on the final cover: Phi >= %.4f (inner LP %.4f, ratio %.5f) rows %d cpu %.1f' % (
                case, res_.fun, res.fun, res.fun / res_.fun, nr_, low['cpu']), flush=True)
    rec = dict(case=case, d0=d0, dmax=dmax, lower_bound=low, split=split, delta=delta, margin=margin, knots=knots, kap=str(kap), kapp=str(kapp),
               n_knots=[len(ko), len(ki)], hist=hist, final=hist[-1], cpu=dict(cpu, total=time.process_time() - T0), VmHWM=hwm(),
               ao=tao.tolist(), ai=tai.tolist(), ko=ko.tolist(), ki=ki.tolist())
    tag = tag or 'd%d-%d_%s_m%g_k%s' % (d0, dmax, split, margin, knots)
    if write:
        B = np.array([C.boxes([i]) for i in leaves]).reshape(len(leaves), 4)
        np.savez('%s/r/r1ca_%s_%s.npz' % (W, case, tag), ko=ko, ao=tao, ki=ki, ai=tai, boxes=B, depth=np.array([C.depth[i] for i in leaves]),
                 lam=lam, kap=kapf, kapp=kappf)
        json.dump(rec, open('%s/out/r1ca_%s_%s.json' % (W, case, tag), 'w'), indent=0)
    ratetest.set_kappa()
    return rec, (ko, tao, ki, tai), (C, leaves, lam)


# ------------------------------------------------------------------------------------- WPE-K: Kelley's cutting planes
def cell_cuts_at(P, C, ids, N, mu, al, be, kap, kapp, blk=250):
    """per cell: lam = max over the x pieces of lambda_max(D^-1/2 Mbar D^-1/2) at the diagonal of R2, D = (al + kap be) Eo,lo +
    (be + kap' al) Ei,lo, and the cut (e_o, e_i, mm)/(e_o + e_i) of the maximising piece's top eigenvector x = D^-1/2 y.  The cut
    is valid for every admissible pair of the cell (tangent-cut lemma) and, where lam > 1, the pair (al, be) violates it, and so
    does every pair below it (the cut's coefficients are nonnegative), the LP's own (alpha_l, beta_l) among them."""
    names = set(P.names()); lam = np.zeros(len(ids)); cu = np.zeros((len(ids), 3))
    for s0 in range(0, len(ids), blk):
        sub = ids[s0:s0 + blk]; sl = slice(s0, s0 + len(sub)); n = len(sub)
        Mb = mbar(lambda nm: P.cell(nm, C, sub).hi, N, names, mu)
        Eo = np.concatenate([np.stack([np.maximum(P.cell('Eo_%d' % k, C, sub).lo, 0) for k in range(4)], -1)] * (N + 1), -1)
        Ei = np.concatenate([np.stack([np.maximum(P.cell('Ei_%d' % k, C, sub).lo, 0) for k in range(4)], -1)] * (N + 1), -1)
        A = (al[sl] + kap * be[sl])[:, None, None]; B = (be[sl] + kapp * al[sl])[:, None, None]
        D = np.maximum(A * Eo + B * Ei, 1e-300)
        s = 1 / np.sqrt(D)
        w, v = np.linalg.eigh(s[..., :, None] * Mb * s[..., None, :])
        top = w[..., -1]; k = np.argmax(top, axis=1); r = np.arange(n)
        x = v[r, k, :, -1] * s[r, k]
        e_o = np.sum(Eo[r, k] * x * x, -1); e_i = np.sum(Ei[r, k] * x * x, -1)
        mm = np.einsum('nd,nde,ne->n', x, Mb[r, k], x); nrm = e_o + e_i
        cu[sl] = np.stack([e_o / nrm, e_i / nrm, mm / nrm], -1); lam[sl] = np.maximum(top[r, k], 0)
        del Mb, Eo, Ei, D
    return lam, cu


def pl_min(kn, a, R):
    """float minimum of the PL function (knots kn, values a, constant outside) over each interval of R: ends and knots inside"""
    lo = np.array([r[0] for r in R]); hi = np.array([r[1] for r in R])
    m = np.minimum(np.interp(lo, kn, a), np.interp(hi, kn, a))
    i0 = np.searchsorted(kn, lo, side='right'); i1 = np.searchsorted(kn, hi, side='left')
    for l in np.nonzero(i1 > i0)[0]:
        m[l] = min(m[l], a[i0[l]:i1[l]].min())
    return m


def kelley_run(case, d=1, knots='n', kap=Fr(1, 100), kapp=Fr(1, 100), rounds=12, eps=2e-4, tag=None, write=True, verbose=True):
    """WPE-K: the exact cell program on the uniform depth-d cover (WPE's cover: slivers stay at depth 0), by Kelley's cutting
    planes.  Round 0 is the LP with the tangent cuts of the 21 ray points of every cell (a relaxation: its value is a lower
    bound on Phi for every PL rate on these knots that passes R2 on this cover).  Each round adds, for every cell whose pair
    (alpha_l, beta_l) -- the LP rates' minimum over the cell's tau-ranges -- violates admissibility (lam > 1 + 1e-9), the cut at
    that pair (cell_cuts_at); every LP stays a
    relaxation, so its value stays a lower bound and rises.  Stop when the LP pairs' max lam <= 1 + eps or after `rounds`.
    Then the rates are raised by s = max(1, max_l lam_l of R2 with the rates themselves) x (1 + 1e-7), which makes every cell
    pass (lam scales as 1/s), and R2 is run again on the scaled rates.  Phi_final / LP bound - 1 is the optimality gap.
    The switch: kelley = 0 (r1ca.run with d0 = dmax) is WPE's R1c with the inner polygons."""
    T0 = time.process_time()
    ratetest.set_kappa(kap, kapp)
    kapf, kappf = float(kap), float(kapp)
    P, Z = provider(case)
    N = Z['C'].shape[0] - 1; mu = float(Z['mu'][0]); uu, vv = Z['uu'], Z['vv']
    t1, t2 = float(Z['t1']), float(Z['t2'])
    ko, ki = knots_for(Z, knots, kapf, kappf)
    nodes = (len(ko) == len(uu) and np.array_equal(ko, uu) and len(ki) == len(vv) and np.array_equal(ki, vv))
    if nodes:
        co, ci = Z['wu'] / (1 - t1), Z['wv'] / (1 - t2)
    else:
        co, ci = int_weights(ko, -10.0, float(uu[-1])) / (1 - t1), int_weights(ki, 0.5, VSTAR) / (1 - t2)
    T = RateTest(P, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    C, _ = grid_cells(T.dom, uu, vv); leaves = list(range(len(C)))
    for _ in range(d):
        nxt = []
        for i in leaves:
            nxt.extend(C.children(i) if C.splittable(i) else [i])
        leaves = nxt
    L = len(leaves)
    t_ = time.process_time()
    ar, CU = cell_rays(P, C, leaves, N, mu, Z['RTS'], cuts=True)
    cpu = dict(rays=time.process_time() - t_, lp=0.0, cuts=0.0, test=0.0)
    T1 = [(float(C.t1[i][0]), float(C.t1[i][1])) for i in leaves]; T2 = [(float(C.t2[i][0]), float(C.t2[i][1])) for i in leaves]
    extra = [[] for _ in range(L)]                      # added cuts per cell
    hist = []; na = len(ko) + len(ki)
    for rnd in range(rounds + 1):
        K = max(len(e) for e in extra)
        cuts = CU
        if K:
            add = np.zeros((K, L, 3))                   # padded with mm = 0 (tangent_rows drops those)
            for l, e in enumerate(extra):
                for q, c in enumerate(e):
                    add[q, l] = c
            cuts = np.concatenate([CU, add], 0)
        t_ = time.process_time()
        eo, ei, nrows, rc, res = lp_cells(ar, Z['RTS'], T1, T2, ko, ki, kapf, kappf, co, ci, poly='tangent', cuts=cuts)
        cpu['lp'] += time.process_time() - t_
        al = pl_min(ko, eo, T1); be = pl_min(ki, ei, T2)          # the rates' own pairs (float): min over each cell's tau-range
        t_ = time.process_time()
        lamLP, cu = cell_cuts_at(P, C, leaves, N, mu, al, be, kapf, kappf)
        cpu['cuts'] += time.process_time() - t_
        bad = np.nonzero(lamLP > 1 + 1e-9)[0]
        st = dict(round=rnd, rows=int(nrows), bound=float(res.fun), lam_max=float(lamLP.max()), n_viol=int(len(bad)),
                  cpu=time.process_time() - T0, VmHWM=hwm())
        hist.append(st)
        if verbose:
            print('%s kelley d%d r%2d rows %7d | LP bound %.5f | rate pairs (float): max lam %.6f, %d cells > 1 | cpu %.0f VmHWM %d' % (
                case, d, rnd, nrows, res.fun, st['lam_max'], len(bad), st['cpu'], st['VmHWM']), flush=True)
        if lamLP.max() <= 1 + eps or rnd == rounds:
            break
        for l in bad:
            extra[l].append(cu[l])
    tao, tai = eo / (1 - t1), ei / (1 - t2)
    t_ = time.process_time()
    Pr, _ = provider(case, rates=(ko, tao, ki, tai), Z=Z)
    Tr = RateTest(Pr, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    lam0 = Tr.test(C, leaves)['lam']
    s = max(1.0, float(lam0.max())) * (1 + 1e-7)
    tao, tai = tao * s, tai * s
    Pr, _ = provider(case, rates=(ko, tao, ki, tai), Z=Z)
    Tr = RateTest(Pr, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    lam = Tr.test(C, leaves)['lam']
    cpu['test'] = time.process_time() - t_
    pe = phi_ends(Z, ko, tao, ki, tai)
    obj = float(np.dot(co * (1 - t1), tao) + np.dot(ci * (1 - t2), tai))
    fin = dict(cells=L, scale=s, lam_unscaled_max=float(lam0.max()), lam_max=float(lam.max()), fail=int(np.sum(lam > 1)),
               Phi_o=pe[0], Phi_i=pe[1], Phi=pe[0] + pe[1], obj=obj, bound=hist[-1]['bound'], bound0=hist[0]['bound'],
               gap=obj / hist[-1]['bound'] - 1)
    if verbose:
        print('%s kelley d%d final: %d cells, scale %.6f, R2 max lam %.6f, %d fail | Phi %.4f + %.4f = %.4f | LP bound %.5f (round 0 %.5f), '
              'objective %.5f, gap %.4f %% | cpu %s VmHWM %d' % (case, d, L, s, fin['lam_max'], fin['fail'], pe[0], pe[1], fin['Phi'],
              fin['bound'], fin['bound0'], obj, 100 * fin['gap'], {k: round(v, 1) for k, v in cpu.items()}, hwm()), flush=True)
    rec = dict(case=case, d=d, knots=knots, kap=str(kap), kapp=str(kapp), n_knots=[len(ko), len(ki)], hist=hist, final=fin,
               cpu=dict(cpu, total=time.process_time() - T0), VmHWM=hwm())
    tag = tag or 'kel_d%d_k%s' % (d, knots)
    if write:
        B = np.array([C.boxes([i]) for i in leaves]).reshape(L, 4)
        np.savez('%s/r/r1ca_%s_%s.npz' % (W, case, tag), ko=ko, ao=tao, ki=ki, ai=tai, boxes=B, depth=np.array([C.depth[i] for i in leaves]),
                 lam=lam, kap=kapf, kapp=kappf)
        json.dump(rec, open('%s/out/r1ca_%s_%s.json' % (W, case, tag), 'w'), indent=0)
    ratetest.set_kappa()
    return rec, (ko, tao, ki, tai), (C, leaves, lam)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('case'); ap.add_argument('--d0', type=int, default=1); ap.add_argument('--dmax', type=int, default=3)
    ap.add_argument('--split', default='dual'); ap.add_argument('--delta', type=float, default=0.01)
    ap.add_argument('--margin', type=float, default=1.0); ap.add_argument('--knots', default='n')
    ap.add_argument('--kap', default='1/100,1/100'); ap.add_argument('--rounds', type=int, default=40)
    ap.add_argument('--rtol', type=float, default=1e-4); ap.add_argument('--tag', default=None)
    ap.add_argument('--outer', default='', help="'tangent' or 'polygon': the lower bound on the final cover"); ap.add_argument('--maxleaves', type=int, default=28000)
    ap.add_argument('--kelley', type=int, default=0, help='K > 0: the exact program on the uniform depth-d0 cover by K Kelley rounds (0: WPE R1c)')
    ap.add_argument('--eps', type=float, default=2e-4)
    a = ap.parse_args()
    k1, k2 = [Fr(x) for x in a.kap.split(',')]
    if a.kelley > 0:
        kelley_run(a.case, a.d0, a.knots, k1, k2, a.kelley, a.eps, a.tag)
        sys.exit(0)
    run(a.case, a.d0, a.dmax, a.split, a.delta, a.margin, a.knots, k1, k2, a.rounds, a.rtol, a.tag, maxleaves=a.maxleaves, outer=a.outer)
