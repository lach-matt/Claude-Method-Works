"""RIG-S3-A2: proved enclosures [L, U] of suprema over D^kappa of cell-enclosed quantities, by branch and bound.
U = the largest cell upper bound over a cover of D^kappa (cells that may meet it; a cell's upper bound holds at every point of
the cell, so U >= sup); L = the largest lower bound at points provably in D^kappa (degenerate cells at the centres of the top
cells); the cells whose upper bound exceeds L (1 + tol) for some tracked name are bisected in t, sigma and x (8 children),
the hottest first, until the budget is spent.
usage: supbb.py SEED DOM ORDER NT NS NX TOL MAXCELLS [--hot K]
  ORDER 1: tier2g.py (order-1 jets): DT (the program's ZT), DZmax (DZ1), zfr (frak z); and the cover's distribution of zfr
  ORDER 2: order2.py (order-2 jets): DDZmax (DZ2's role), zp (frak z'), Rcal, C1, rsharp, HS, DDT; and lf3.item4 at the
           equaliser upsilon_0(p) with h = H (default 2e-4, >= every case's cap of s_1; k_sharp, k_tr and so every
           item-4 quantity are nondecreasing in h): z1u, z2u (frak z_1^upsilon, frak z_2^upsilon), saved, not tracked.
  The final cover and every cell's (upper, lower) are saved to sup_sSEED_DOM_oORDER.npz: a lookup table of proved bounds
  (each cell's bound holds at every point of the cell; a query cell takes the maximum over the table cells it meets)."""
import sys, json, time, numpy as np
import cells as CL, cells3 as C3, tmk as TK, face as FC, tier2g as TG, order2 as O2, lf3, dzlo

a = [x for x in sys.argv[1:] if not x.startswith('--')]
opt = dict(zip(sys.argv[1::1], sys.argv[2::1]))
SEED, DOM, ORDER = int(a[0]), a[1], int(a[2])
NT, NS, NX, TOL, MAXC = int(a[3]), int(a[4]), int(a[5]), float(a[6]), int(a[7])
HOTK = int(opt.get('--hot', '64')); H = opt.get('--h', '2e-4')
TK.set_order(3)
bg = CL.Background(SEED); dom = FC.Domain(DOM)
if ORDER == 1:
    NAMES = ('DT', 'DZmax', 'zfr', 'nT'); EXTRA = ('sumDZ2', 'sumK2', 'K2max', 'Ddg')
    def f(bx):
        r = TG.cell_bounds_all(bg, bx)
        return {k: r[k] for k in NAMES + EXTRA}
else:
    NAMES = ('DDZmax', 'zp', 'Rcal', 'C1', 'rsharp', 'HS', 'DDT')
    EXTRA = ('z1p', 'z2p', 'DT', 'DZmax', 'sumDK2', 'sumDDK2', 'z1u', 'z2u', 'Ksharp', 'kGam', 'Krecr')
    def f(bx):
        out = {k: (np.zeros(len(bx)), np.zeros(len(bx))) for k in NAMES + EXTRA}
        for b0 in range(0, len(bx), 256):
            b_ = bx[b0:b0 + 256]
            F, ucx = C3.cell_jets_tmk_shared(bg, b_, 2)
            r = O2.cell_bounds2(bg, b_, F=(F, ucx))
            I3 = lf3.item3(F, ucx[2], ucx[0]); r.update(lf3.item4(I3, r, H, 'opt'))
            for k in NAMES + EXTRA:
                out[k][0][b0:b0 + 256] = np.broadcast_to(r[k][0], (len(b_),)); out[k][1][b0:b0 + 256] = np.broadcast_to(r[k][1], (len(b_),))
        return out


CH = 64 if ORDER == 2 else 1024


def evaluate(bx):
    if len(bx) > CH:
        P = [evaluate(bx[i:i + CH]) for i in range(0, len(bx), CH)]
        return {k: (np.concatenate([p[k][0] for p in P]), np.concatenate([p[k][1] for p in P])) for k in NAMES + EXTRA}
    try:
        return f(bx)
    except AssertionError:
        if len(bx) == 1:
            return {k: (np.array([np.inf]), np.array([0.0])) for k in NAMES + EXTRA}
        h = len(bx) // 2
        A, B = evaluate(bx[:h]), evaluate(bx[h:])
        return {k: (np.concatenate([A[k][0], B[k][0]]), np.concatenate([A[k][1], B[k][1]])) for k in NAMES + EXTRA}


T0 = time.time()
t0, t1 = dom.t_range()
bx = FC.grid_boxes(t0, t1, NT, NS, NX)
may, _ = dom.flags(bx); bx = bx[may]
V = evaluate(bx)
res = dict(seed=SEED, dom=DOM, order=ORDER, grid=[NT, NS, NX], cover_cells=len(bx),
           cover_quantiles={k: [float(v) for v in np.quantile(V[k][0][np.isfinite(V[k][0])], [0, 0.1, 0.5, 0.9, 1])] for k in NAMES})
print('cover %d cells %.0fs; upper quantiles %s' % (len(bx), time.time() - T0, json.dumps(res['cover_quantiles'])), flush=True)
L = {k: 0.0 for k in NAMES}; Lpt = {k: None for k in NAMES}
seen = set()


def probe(bx, V):
    """lower bounds at the centres of the top cells, where the centre is provably in D^kappa"""
    cand = set()
    for k in NAMES:
        for i in np.argsort(-V[k][0])[:6]:
            cand.add(int(i))
    pts = []
    for i in sorted(cand):
        c = CL.snap(0.5 * (bx[i, :, 0] + bx[i, :, 1]))
        key = tuple(np.round(c, 12))
        if key in seen: continue
        seen.add(key)
        pts.append([[c[0], c[0]], [c[1], c[1]], [c[2], c[2]]])
    if not pts: return
    pts = np.array(pts)
    _, sure = dom.flags(pts); pts = pts[sure]
    if not len(pts): return
    P = evaluate(pts)
    if ORDER == 1:                               # tier2g's DZmax lower is 0; dzlo.py's orbit lower at the points
        P['DZmax'] = (P['DZmax'][0], np.maximum(P['DZmax'][1], dzlo.lower(bg, pts)))
    for k in NAMES:
        j = int(np.argmax(P[k][1]))
        if P[k][1][j] > L[k]:
            L[k] = float(P[k][1][j]); Lpt[k] = pts[j, :, 0].tolist()


probe(bx, V)
computed = len(bx); lev = 0; log = []
while True:
    U = {k: float(np.max(V[k][0])) for k in NAMES}
    gap = {k: (U[k] / L[k] - 1 if L[k] > 0 else np.inf) for k in NAMES}
    score = np.max(np.array([V[k][0] / max(L[k], 1e-300) for k in NAMES]), axis=0)
    hot = score > 1 + TOL
    log.append(dict(level=lev, cells=len(bx), computed=computed, U=U, L=dict(L), gap=gap, hot=int(hot.sum()), t=time.time() - T0))
    print('level %d: %d cells (%d computed), hot %d; %s; %.0fs' % (lev, len(bx), computed, hot.sum(),
          ' '.join('%s [%.5g, %.5g]' % (k, L[k], U[k]) for k in NAMES), time.time() - T0), flush=True)
    if not hot.any() or computed + 8 * min(hot.sum(), HOTK) > MAXC:
        break
    idx = np.nonzero(hot)[0]
    idx = idx[np.argsort(-score[idx])][:HOTK]
    sel = np.zeros(len(bx), bool); sel[idx] = True
    hb = bx[sel]; mid = CL.snap(0.5 * (hb[:, :, 0] + hb[:, :, 1]))
    kids = []
    for bits in range(8):
        c_ = hb.copy()
        for ax in range(3):
            if (bits >> ax) & 1: c_[:, ax, 0] = mid[:, ax]
            else: c_[:, ax, 1] = mid[:, ax]
        kids.append(c_)
    kids = np.concatenate(kids)
    mk, _ = dom.flags(kids); kids = kids[mk]
    Vk = evaluate(kids)
    bx = np.concatenate([bx[~sel], kids])
    V = {k: (np.concatenate([V[k][0][~sel], Vk[k][0]]), np.concatenate([V[k][1][~sel], Vk[k][1]])) for k in NAMES + EXTRA}
    computed += len(kids); lev += 1
    probe(bx, V)
np.savez_compressed('sup_s%d_%s_o%d.npz' % (SEED, DOM, ORDER), boxes=bx, names=np.array(NAMES + EXTRA),
                    up=np.array([V[k][0] for k in NAMES + EXTRA]), lo=np.array([V[k][1] for k in NAMES + EXTRA]), h=H)
res.update(h=H if ORDER == 2 else None, extra_sup={k: float(np.max(V[k][0])) for k in EXTRA}, L=L, U={k: float(np.max(V[k][0])) for k in NAMES}, L_point=Lpt, levels=log, total_s=time.time() - T0,
           done=not hot.any())
res['gap'] = {k: (res['U'][k] / L[k] - 1 if L[k] > 0 else None) for k in NAMES}
json.dump(res, open('sup_s%d_%s_o%d.json' % (SEED, DOM, ORDER), 'w'), indent=1, default=float)
print('RESULT sup over D^kappa (seed %d, %s): %s' % (SEED, DOM, ' '.join('%s in [%.6g, %.6g]' % (k, L[k], res['U'][k]) for k in NAMES)), flush=True)
