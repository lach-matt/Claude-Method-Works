"""DZ-FIX: proved enclosures at the evaluation's own grid points (levelJ.py: tg = nodes(48), sg = nodes(37), xg = gauss(15),
the chart (t, sigma, x) of sources.Chart(-10, -1.1, 0.5, 3.5), which is che's chart (t, sigma, x) of S-RIG: val_o2c.py
passes the same (tg, sg, xg) to both).  Each grid point p is enclosed in a thin box [snap_down(p), snap_up(p)] on the
2^-24 grid (width <= 2^-24 per axis; a point already on the grid is a degenerate box), and the S-RIG code (rig5w:
tier2g.side_bounds at order 1 and order2.py's order-2 Gram part, copied below without change of method) gives per box
(upper, lower) of
  DDZmax = max_Z |D^2 Z| (Z in Gamma; mixed rotations through the Gram matrix of the D^2 Z_s, as order2.side_bounds2),
  DZmax  = max_Z |D Z|, DT = |D T|, nT = |T|, K2max = max_ab |K_ab|^2, zfr = frak z (Gram form, tier2g), zfr_tri.
The curvature operators of order2.side_bounds2 are not formed (not needed).  Read only: rig5w/ is imported, not edited.
usage: encl.py SEED [batch] [limit]   -> encl_s<SEED>.npz (checkpointed every batch)"""
import sys, os, time, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
RIG = os.path.join(HERE, '..', 'rig5w')
sys.path.insert(0, RIG)
import cells as CL, cells3 as C3, che as CH, tmk as TK, tier2g as TG, order2 as O2, face as FC
from ball import U, ETA

SEED = int(sys.argv[1]); BATCH = int(sys.argv[2]) if len(sys.argv) > 2 else 160
LIMIT = int(sys.argv[3]) if len(sys.argv) > 3 else None
TK.set_order(int(os.environ.get("DZ_TMK", "1")))   # order 1 on thin boxes: uppers agree with order 3 to 5e-12 (tested)


def nodes(n):
    return np.cos(np.pi * np.arange(n) / (n - 1))[::-1]


def gauss(n):
    return np.cos(np.pi * (np.arange(n) + 0.5) / n)[::-1]


def thin(p):
    lo = np.floor(np.asarray(p, float) / CL.SNAP) * CL.SNAP
    hi = np.ceil(np.asarray(p, float) / CL.SNAP) * CL.SNAP
    assert np.all(lo <= p) and np.all(p <= hi)
    return lo, hi


def side_slim(C):
    """tier2g.side_bounds (order one) and the order-2 max_Z |D^2 Z| of order2.side_bounds2 (verbatim method)"""
    ob = TG.side_bounds(C)
    out = {k: ob[k] for k in ('DT', 'DZmax', 'zfr', 'zfr_tri', 'nT', 'K2max', 'sumDZ2')}
    n = np.size(C.Xval.lower())
    T = C.T
    out['DDT'] = O2._norm_ud(C, C.cov(C.cov(T)))
    K12 = CH.Ten('u', (0, 0), {(2,): CH.const_like(C.c_, -1.0, C.N), (3,): CH.const_like(C.c_, 1.0, C.N)}, C.N)
    K34 = CH.Ten('u', (0, 0), {(4,): CH.const_like(C.c_, 1.0, C.N)}, C.N)
    dmax_up = out['DDT'][0]; dmax_lo = out['DDT'][1]
    for nm, K in (('DDK12', K12), ('DDK34', K34)):
        out[nm] = O2._norm_ud(C, C.cov(C.cov(K)))
        dmax_up = np.maximum(dmax_up, out[nm][0]); dmax_lo = np.maximum(dmax_lo, out[nm][1])
    Zs = [C.field_Z(s1, s2) for (s1, s2) in TG.SGN]
    DD = [C.cov(C.cov(Z)) for Z in Zs]
    H = TG.gram0(C, DD)
    Hlo = np.zeros((n, 4, 4)); Hhi = np.zeros((n, 4, 4))
    for (i, j), F in H.items():
        Hlo[:, i, j], Hhi[:, i, j] = O2._rng(F)
    iu = np.triu_indices(4, 1)
    for X in (Hlo, Hhi):
        X[:, iu[1], iu[0]] = X[:, iu[0], iu[1]]
    lamH, okH = TG.lam_max_upper(Hlo, Hhi)
    dK = np.sqrt(np.maximum(lamH, 0.0) * 0.25 * (1 + 2 * U)) * (1 + 2 * U) + ETA
    kl = np.full(n, -np.inf)
    for c in TG.ORBIT:
        v = np.zeros(n)
        for i in range(4):
            for j in range(4):
                if c[i, j] > 0: v = v + Hlo[:, i, j]
                elif c[i, j] < 0: v = v - Hhi[:, i, j]
        v = v / 16.0 - (16 * U) * np.sum(np.maximum(np.abs(Hlo), np.abs(Hhi)), axis=(1, 2)) / 16.0 - ETA
        kl = np.maximum(kl, v)
    dKl = np.sqrt(np.maximum(kl, 0.0) * (1 - 4 * U)) * (1 - 2 * U)
    out['DDZmax'] = ((np.maximum(dmax_up, dK)) * (1 + 2 * U) + ETA, np.maximum(dmax_lo, dKl))
    out['okH'] = (okH.astype(float), okH.astype(float))
    return out


NAMES = ('DDZmax', 'DZmax', 'DT', 'zfr', 'zfr_tri', 'nT', 'K2max', 'sumDZ2', 'DDT', 'DDK12', 'DDK34', 'okH')


def bounds(bg, boxes):
    n = len(boxes); N = 2
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, boxes, N)
    sideA = boxes[:, 2, 1] <= 0; sideB = boxes[:, 2, 0] >= 0
    assert np.all(sideA | sideB)
    res = {k: (np.full(n, np.nan), np.full(n, np.nan)) for k in NAMES}
    for side, msk in (('A', sideA), ('B', sideB & ~sideA)):
        sel = np.nonzero(msk)[0]
        if len(sel) == 0: continue
        Fs = {k: CH.BJet(v.c[:, sel], N) for k, v in F.items()}
        C = CH.Chart(Fs, Ut[sel], Xt[sel], N, side=side)
        ob = side_slim(C)
        for k in NAMES:
            res[k][0][sel] = np.ravel(ob[k][0]); res[k][1][sel] = np.ravel(ob[k][1])
    return res


if __name__ == '__main__':
    tg, sg, xg = nodes(48), nodes(37), gauss(15)
    P = np.array([[t, s, x] for t in tg for s in sg for x in xg])          # t-major, as U.ravel() in levelJ
    lo, hi = thin(P)
    boxes = np.stack([lo, hi], axis=-1)                                     # (n, 3, 2)
    n = len(boxes) if LIMIT is None else LIMIT
    out = os.path.join(HERE, 'encl_s%d%s.npz' % (SEED, '' if LIMIT is None else '_test%d' % LIMIT))
    have = {}
    if os.path.exists(out) and LIMIT is None:
        Z = np.load(out); have = {k: Z[k] for k in Z.files}
    done = int(have['done']) if 'done' in have else 0
    R = {k: (have.get(k + '_up', np.full(len(boxes), np.nan)), have.get(k + '_lo', np.full(len(boxes), np.nan))) for k in NAMES}
    bg = CL.Background(SEED)
    domA, domS = FC.Domain('A'), FC.Domain('S')
    fA = domA.flags(boxes); fS = domS.flags(boxes)
    T0 = time.time()
    for i0 in range(done, n, BATCH):
        i1 = min(i0 + BATCH, n)
        r = bounds(bg, boxes[i0:i1])
        for k in NAMES:
            R[k][0][i0:i1] = r[k][0]; R[k][1][i0:i1] = r[k][1]
        done = i1
        sv = {'done': np.array(done), 'P': P, 'boxes': boxes, 'mayA': fA[0], 'sureA': fA[1], 'mayS': fS[0], 'sureS': fS[1]}
        for k in NAMES:
            sv[k + '_up'] = R[k][0]; sv[k + '_lo'] = R[k][1]
        np.savez(out + '.tmp.npz', **sv); os.replace(out + '.tmp.npz', out)
        print('[s%d] %d/%d  %.0f s  (%.3f s/pt)' % (SEED, done, n, time.time() - T0, (time.time() - T0) / max(done - 0, 1)), flush=True)
    print('done', flush=True)
