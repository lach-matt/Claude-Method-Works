"""RIG-S3: validation of tier2.py.  (1) points: degenerate cells at a tensor grid; the program's Ddv + kap' Ddu and DT
(pointx.extra) against the enclosures of Ddg_prog and DT; Ddg <= Ddg_prog; (2) cells: containment of the program's
values sampled in random cells, widths; (3) the record constants DZ1, ZT against the cell maxima.
usage: val_t2.py SEED [NCELL]"""
import sys, json, time, numpy as np
import cells as CL, tmk as TK, tier2 as T2
SEED = int(sys.argv[1]); NC = int(sys.argv[2]) if len(sys.argv) > 2 else 16
TK.set_order(3)
bg = CL.Background(SEED)
res = dict(seed=SEED)
T0 = time.time()
tg = CL.snap(np.array([-0.97, -0.6, -0.1, 0.3, 0.71, 0.93])); sg = CL.snap(np.array([-0.99, -0.4, 0.2, 0.8, 0.999]))
xg = CL.snap(np.array([-0.999, -0.5, -0.1, 0.1, 0.62, 0.9995]))
boxes = np.array([[[t, t], [s, s], [x, x]] for t in tg for s in sg for x in xg])
B = T2.cell_bounds(bg, boxes)
P = T2.prog_points(tg, sg, xg, SEED)
pts = {}
for nm, key in (('Ddg_prog', 'Ddg_prog'), ('DT', 'DT')):
    up = B[nm][0]; lo = B[nm][1] if nm == 'DT' else None; pv = P[key]
    ok = pv <= up * (1 + 1e-9) + 1e-12
    if lo is not None: ok &= pv >= lo * (1 - 1e-9) - 1e-12
    pts[nm] = dict(contained=int(ok.sum()), n=int(ok.size), max_rel_dev_vs_up=float(np.max(np.abs(up - pv) / np.maximum(np.abs(pv), 1e-300))))
pts['Ddg<=Ddg_prog'] = int(np.sum(B['Ddg'][0] <= B['Ddg_prog'][0] * (1 + 1e-9)))
r = B['Ddg'][0] / np.maximum(P['Ddg_prog'], 1e-300)
pts['Ddg/Ddg_prog'] = [float(np.min(r)), float(np.median(r)), float(np.max(r))]
pts['zfr'] = [float(np.min(B['zfr'][0])), float(np.median(B['zfr'][0])), float(np.max(B['zfr'][0]))]
pts['DZmax_max'] = float(np.max(B['DZmax'][0])); pts['DT_max'] = float(np.max(B['DT'][0]))
res['points'] = pts
print('points (%d): %s  (%.0fs)' % (len(boxes), json.dumps(pts), time.time() - T0), flush=True)
rng = np.random.default_rng(7 + SEED)
res['cells'] = {}
for (dt, ds, dx) in [(1 / 16, 1 / 16, 1 / 8), (1 / 64, 1 / 64, 1 / 32)]:
    bx = []
    for _ in range(NC):
        t0 = CL.snap(rng.uniform(-1, 1 - dt)); s0 = CL.snap(rng.uniform(-1, 1 - ds)); x0 = CL.snap(rng.uniform(-1, 1 - dx))
        if x0 < 0 < x0 + dx: x0 = CL.snap(-dx)
        bx.append([[float(t0), float(t0 + dt)], [float(s0), float(s0 + ds)], [float(x0), float(x0 + dx)]])
    bx = np.array(bx)
    t1 = time.time(); Bc = T2.cell_bounds(bg, bx); tc = time.time() - t1
    viol = {'Ddg_prog': 0, 'DT': 0}; rel = {k: [] for k in T2.NAMES2}
    for i, b in enumerate(bx):
        g = [CL.snap(np.linspace(b[a, 0], b[a, 1], 3)) for a in range(3)]
        Pc = T2.prog_points(g[0], g[1], g[2], SEED)
        if np.any(Pc['Ddg_prog'] > Bc['Ddg_prog'][0][i] * (1 + 1e-9) + 1e-12): viol['Ddg_prog'] += 1
        if np.any(Pc['DT'] > Bc['DT'][0][i] * (1 + 1e-9) + 1e-12) or np.any(Pc['DT'] < Bc['DT'][1][i] * (1 - 1e-9) - 1e-12): viol['DT'] += 1
        for k in ('Ddg', 'nT', 'DT'):
            rel[k].append((Bc[k][0][i] - Bc[k][1][i]) / max(Bc[k][0][i], 1e-300))
    key = 'dt=%g ds=%g dx=%g' % (dt, ds, dx)
    res['cells'][key] = dict(n=NC, time_s=tc, viol=viol, rel_med={k: float(np.median(v)) for k, v in rel.items() if v})
    print(key, res['cells'][key], flush=True)
json.dump(res, open('val_t2_s%d.json' % SEED, 'w'), indent=1)
print('done %.0fs' % (time.time() - T0))
