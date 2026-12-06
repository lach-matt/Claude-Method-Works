"""RIG-LIE: conditioning of the letters' complex words on cells (as RIG-COND t_cond.py for |R^|): cells of half-width
2^-e at random locations of the case's chart box (t up to t(u*), sigma and x over [-1, 1], one chart side per cell),
order-K Taylor-model enclosure [lo, up] of each word's k-norm (proved), and the engine's thin-ball values at the 27
points of a 3^3 grid of the cell (computed; the engine is checked against lie5c by val_che.py) for containment and the
range actually spanned.  Words: those of Lambda_1, Lambda^R_0 and H'_0 (|B| = 0, jets of order 3):
|pi^T|, |G'[pi^T]|, |D G'[pi^T]|, |pi^Z++|, |G'[pi^Z++]|, |D G'[pi^Z++]|, |R^|, |(pi^T)^##(E1, E1)|, |(pi^Z++)^##(E1,E1)|.
usage: t_condl.py SEED DOM K NLOC e1 e2 ...  -> tcondl_s<SEED>_<DOM>_K<K>.json"""
import sys, time, json, math, numpy as np
import cells as CL, cells3 as C3, che as CH, tmk as TK, ball as BL
from ball import U
SEED, DOM, Kk, NLOC = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
SEED = int(SEED)
EXPS = [int(e) for e in sys.argv[5:]]
TK.set_order(Kk)
bg = CL.Background(SEED)
WORDS = [('P', 0), ('G1', 0), ('G2', 0), ('P', 1), ('G1', 1), ('G2', 1), ('R', 0), ('H', 0), ('H', 1)]


def t_of_u_upper(us):
    w = BL.asball(-(us + 1.0)) / CL.CHART.a
    xi = -((w + (w * w + 1.0).sqrt()).log())
    return math.ceil(float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper()) / CL.SNAP) * CL.SNAP


t_end = t_of_u_upper(-2.0) if DOM == 'A' else 1.0
box = np.array([[-1.0, t_end], [-1.0, 1.0], [-1.0, 1.0]])
rng = np.random.default_rng(1000 * SEED + (1 if DOM == 'A' else 2) + 7)
loc = np.column_stack([rng.uniform(box[i, 0], box[i, 1], NLOC) for i in range(3)])


def mkcells(h):
    cs = np.zeros((NLOC, 3, 2))
    for i in range(3):
        c = CL.snap(loc[:, i])
        lo = np.maximum(np.minimum(c - h, box[i, 1] - 2 * h), box[i, 0])
        if i == 2:                                            # keep each cell on one chart side
            lo = np.where((lo < 0) & (lo + 2 * h > 0), np.where(c < 0, -2 * h, 0.0), lo)
        cs[:, i, 0] = lo; cs[:, i, 1] = lo + 2 * h
    return cs


def words_on(C):
    """{word: (lo, up)} of the k-norms of the words on a chart (arrays over its cells/points)"""
    out = {}
    T = C.T; Z = C.field_Z(1, 1)
    for z, Y in ((0, T), (1, Z)):
        dY = C.dvec(Y)
        p = C.lie(Y, C.g, dY); g1 = C.gprime(p); g2 = C.cov(g1)
        for nm, T_ in (('P', p), ('G1', g1), ('G2', g2)):
            S = C.norm2(T_)
            out[(nm, z)] = (np.sqrt(np.maximum(S.c[0].lower(), 0)), np.sqrt(np.maximum(S.c[0].upper(), 0)))
        hu = C.raise2(p)
        Fv, q = C.contract_vec(hu, C.E1)
        xu = np.maximum(C.Xval.upper(), 0.0); xl = np.maximum(C.Xval.lower(), 0.0)
        out[('H', z)] = (Fv.c[0].abslo() * np.sqrt(xl) ** abs(q), Fv.c[0].absup() * np.sqrt(xu) ** abs(q))
    S = C.norm2(C.riemann_up())
    out[('R', 0)] = (np.sqrt(np.maximum(S.c[0].lower(), 0)), np.sqrt(np.maximum(S.c[0].upper(), 0)))
    return out


def by_side(cells, Fj, Ut, Xt, point):
    """evaluate words_on per chart side; returns {word: (lo, up)} over all cells"""
    xs_lo = cells[:, 2, 0]; xs_hi = cells[:, 2, 1]
    res = {}
    for side, msk in (('A', xs_hi <= 0), ('B', xs_lo >= 0)):
        sel = np.nonzero(msk)[0]
        if len(sel) == 0: continue
        Fs = {k: CH.BJet(v.c[:, sel], 3) for k, v in Fj.items()}
        C = CH.Chart(Fs, Ut[sel], Xt[sel], 3, side=side)
        w = words_on(C)
        for k, (lo, up) in w.items():
            if k not in res: res[k] = (np.zeros(len(cells)), np.zeros(len(cells)))
            res[k][0][sel] = lo; res[k][1][sel] = up
    return res


out = {'seed': SEED, 'dom': DOM, 'K': Kk, 'nloc': NLOC, 'levels': []}
for e in EXPS:
    h = 2.0 ** -e
    cs = mkcells(h)
    T0 = time.time()
    try:
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cs, 3)
        enc = by_side(cs, F, Ut, Xt, False)
    except AssertionError as ex:
        print('h 2^-%d: fails: %s' % (e, ex), flush=True); continue
    tt = time.time() - T0
    # thin-ball samples at 3^3 points per cell (cells.cell_jets point mode, one tensor grid per cell), one chart batch
    pts, Fs_, Us_, Xs_ = [], [], [], []
    for j in range(NLOC):
        g = [np.linspace(cs[j, i, 0], cs[j, i, 1], 3) for i in range(3)]
        Fq, (Uq, Vq, Xq) = CL.cell_jets(bg, [(a, a) for a in g[0]], [(a, a) for a in g[1]], [(a, a) for a in g[2]], 3, point=True)
        Fs_.append({k: v.c.reshape((v.c.shape[0], -1)) for k, v in Fq.items()}); Us_.append(Uq.reshape(-1)); Xs_.append(Xq.reshape(-1))
        xx = np.broadcast_to(g[2][None, None, :], (3, 3, 3)).reshape(-1)
        pts += [[[0, 0], [0, 0], [x_, x_]] for x_ in xx]
    pts = np.array(pts, float)
    Fp = {k: CH.BJet(BL.concatenate([f[k] for f in Fs_], axis=1), 3) for k in Fs_[0]}
    Up = BL.concatenate(Us_, axis=0); Xp = BL.concatenate(Xs_, axis=0)
    smp = by_side(pts, Fp, Up, Xp, True)
    rec = dict(e=e, h=h, t_cells_s=tt, ms_per_cell=1e3 * tt / NLOC, words={})
    for k in WORDS:
        lo, up = enc[k]
        v = smp[k][1].reshape(NLOC, 27)           # thin: upper ~ value
        vmin, vmax, vmid = v.min(axis=1), v.max(axis=1), v[:, 13]
        bad = int(((v > up[:, None] * (1 + 1e-9) + 1e-12) | (v < lo[:, None] * (1 - 1e-9) - 1e-12)).sum())
        wid = up - lo
        ok = vmid > 1e-9 * max(vmid.max(), 1e-300)
        rec['words']['%s%d' % k] = dict(contain_violations=bad, relw_median=float(np.median(wid[ok] / vmid[ok])),
                                        relw_max=float(np.max(wid[ok] / vmid[ok])),
                                        over_median=float(np.median(wid[ok] / np.maximum(vmax - vmin, 1e-300)[ok])),
                                        up_over_max_median=float(np.median(up[ok] / vmax[ok])), up_over_max_max=float(np.max(up[ok] / vmax[ok])))
    out['levels'].append(rec)
    print('h 2^-%d: %.1f s for %d cells; ' % (e, tt, NLOC) + '; '.join('%s rel %.3g over %.3g up/max %.3g viol %d' % (
        k, r['relw_median'], r['over_median'], r['up_over_max_median'], r['contain_violations']) for k, r in rec['words'].items()), flush=True)
json.dump(out, open('tcondl_s%d_%s_K%d.json' % (SEED, DOM, Kk), 'w'), indent=1)
