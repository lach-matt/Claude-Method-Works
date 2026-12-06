"""R-PORT-B: (1) every table's up ends finite, no NaN; (2) random points provably in D^kappa (dom.flags 'sure' on a thin box)
lie in at least one table cell; (3) the table cells' union vs. the 'may' grid; (4) cells of the table that miss D^kappa."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code'))
import face as FC
rng = np.random.default_rng(19)
out = {}
for fn, dom in [('sup_s1_A_o1.npz', 'A'), ('sup_s2_A_o1.npz', 'A'), ('sup_s1_S_o1.npz', 'S'), ('sup_s2_S_o1.npz', 'S'),
                ('sup_s1_S_o2.npz', 'S'), ('sup_s2_S_o2.npz', 'S'), ('sup_s1_S_o2.npz', 'A'), ('sup_s2_S_o2.npz', 'A')]:
    z = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code', fn))
    bx, up, lo = z['boxes'], z['up'], z['lo']
    names = [str(n) for n in z['names']]
    D = FC.Domain(dom)
    t0, t1 = D.t_range()
    fin = bool(np.all(np.isfinite(up))); nan = int(np.isnan(up).sum()) + int(np.isnan(lo).sum())
    bad_order = int((lo > up).sum())
    # random points
    N = 20000
    pts = np.stack([rng.uniform(t0, t1, N), rng.uniform(-1, 1, N), rng.uniform(-1, 1, N)], 1)
    thin = np.stack([pts, pts], 2)
    _, sure = D.flags(thin); P = pts[sure]
    inside = np.zeros(len(P), bool)
    for i0 in range(0, len(P), 2000):
        q = P[i0:i0 + 2000]
        m = np.ones((len(q), len(bx)), bool)
        for ax in range(3):
            m &= (bx[None, :, ax, 0] <= q[:, None, ax]) & (bx[None, :, ax, 1] >= q[:, None, ax])
        inside[i0:i0 + 2000] = m.any(1)
    may, sure_c = D.flags(bx)
    vol = float(np.prod(bx[:, :, 1] - bx[:, :, 0], axis=1).sum())
    out[fn + ':' + dom] = dict(cells=len(bx), t_range=[t0, t1], tmin=float(bx[:, 0, 0].min()), tmax=float(bx[:, 0, 1].max()),
                              up_finite=fin, nan=nan, lo_gt_up=bad_order, sure_points=int(len(P)), uncovered=int((~inside).sum()),
                              cells_may_meet=int(may.sum()), cells_sure_inside=int(sure_c.sum()), cell_volume=vol)
    print(fn, dom, json.dumps(out[fn + ':' + dom]), flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chk_cover.json'), 'w'), indent=1)
