"""RIG-S3: validation and conditioning of pw.py.
(1) points: the program's float values (pw.prog, levelJ.py's formulas on g0's approximant) at a tensor grid of chart
    points lie in the thin-ball enclosures at the same points (to the program's own float error, 1e-12 relative);
(2) cells: on random cells of three sizes, every sampled program value lies in the cell enclosure, and the width is
    measured: rel = (U - L)/|mid|, over = (U - L)/(max - min of the samples) (the overestimation of the variation).
usage: val_pw.py SEED [K] [NCELL]"""
import sys, json, time, math, numpy as np
import cells as CL, cells3 as C3, tmk as TK, pw
SEED = int(sys.argv[1]); Kk = int(sys.argv[2]) if len(sys.argv) > 2 else 3; NC = int(sys.argv[3]) if len(sys.argv) > 3 else 24
TK.set_order(Kk)
bg = CL.Background(SEED)
rng = np.random.default_rng(11 + SEED)
res = dict(seed=SEED, K=Kk)
T0 = time.time()
# (1) points
tg = CL.snap(np.array([-0.97, -0.6, -0.1, 0.3, 0.71, 0.93])); sg = CL.snap(np.array([-0.99, -0.4, 0.2, 0.8, 0.999])); xg = CL.snap(np.array([-0.999, -0.5, 0.0, 0.62, 0.9995]))
P, (U3, V3, X3) = pw.prog(tg, sg, xg, SEED)
T3, S3, Xg3 = np.meshgrid(tg, sg, xg, indexing='ij')
B = pw.point_values(bg, tg, sg, xg)
pts = {}
for nm in pw.NAMES:
    up, lo = (np.asarray(a).ravel() for a in B[nm]); pv = np.asarray(P[nm]).ravel()
    mid = 0.5 * (up + lo); sc = np.maximum(np.abs(mid), 1e-300)
    ok = (pv <= up + 1e-12 * sc) & (pv >= lo - 1e-12 * sc)
    pts[nm] = dict(contained=int(ok.sum()), n=int(ok.size), max_rel_dev=float(np.max(np.abs(pv - mid) / sc)), max_rel_rad=float(np.max((up - lo) / (2 * sc))))
res['points'] = pts
print('points: %d per ingredient; worst containment %d/%d; max rel deviation %.2e; max rel radius %.2e (%.0fs)'
      % (T3.size, min(v['contained'] for v in pts.values()), T3.size, max(v['max_rel_dev'] for v in pts.values()),
         max(v['max_rel_rad'] for v in pts.values()), time.time() - T0), flush=True)
# (2) cells
t_end = 1.0
sizes = [(1 / 16, 1 / 16, 1 / 4), (1 / 64, 1 / 64, 1 / 16), (1 / 256, 1 / 256, 1 / 64)]
res['cells'] = {}
for (dt, ds, dx) in sizes:
    boxes = []
    for _ in range(NC):
        t0 = CL.snap(rng.uniform(-1, t_end - dt)); s0 = CL.snap(rng.uniform(-1, 1 - ds)); x0 = CL.snap(rng.uniform(-1, 1 - dx))
        boxes.append([[float(t0), float(t0 + dt)], [float(s0), float(s0 + ds)], [float(x0), float(x0 + dx)]])
    boxes = np.array(boxes)
    t1 = time.time()
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, boxes, 0)
    Bc = pw.bounds(F, Xt, Ut)
    tcell = time.time() - t1
    stat = {nm: dict(viol=0, rel=[], over=[]) for nm in pw.NAMES}
    for i, bx in enumerate(boxes):
        g = [CL.snap(np.linspace(bx[a, 0], bx[a, 1], 3)) for a in range(3)]
        Pc, _ = pw.prog(g[0], g[1], g[2], SEED)
        for nm in pw.NAMES:
            up, lo = float(np.ravel(Bc[nm][0])[i]), float(np.ravel(Bc[nm][1])[i]); pv = np.asarray(Pc[nm]).ravel()
            sc = max(abs(0.5 * (up + lo)), 1e-300)
            if np.any(pv > up + 1e-12 * sc) or np.any(pv < lo - 1e-12 * sc): stat[nm]['viol'] += 1
            stat[nm]['rel'].append((up - lo) / sc)
            var = float(pv.max() - pv.min())
            if var > 1e-13 * sc: stat[nm]['over'].append((up - lo) / var)
    out = {}
    for nm, st in stat.items():
        out[nm] = dict(viol=st['viol'], rel_med=float(np.median(st['rel'])), rel_max=float(np.max(st['rel'])),
                       over_med=float(np.median(st['over'])) if st['over'] else None, over_max=float(np.max(st['over'])) if st['over'] else None)
    key = 'dt=%g ds=%g dx=%g' % (dt, ds, dx)
    res['cells'][key] = dict(n=NC, time_s=tcell, per=out)
    print('%s: %d cells, enclosures %.1fs; violations %d; rel width median %s; over median %s' % (
        key, NC, tcell, sum(v['viol'] for v in out.values()),
        ' '.join('%s %.1e' % (nm, out[nm]['rel_med']) for nm in ('nT', 'kG', 'dgam', 'v2', 'w2', 'k1')),
        ' '.join('%s %.2f' % (nm, out[nm]['over_med']) for nm in ('nT', 'kG', 'dgam', 'v2', 'w2') if out[nm]['over_med'] is not None)), flush=True)
json.dump(res, open('val_pw_s%d_K%d.json' % (SEED, Kk), 'w'), indent=1)
print('done %.0fs' % (time.time() - T0))
