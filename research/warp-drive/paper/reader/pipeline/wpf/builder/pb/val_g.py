"""RIG-S3-A2: validation of tier2g.py (item 1, frak z with the Gram bound).
(1) points (degenerate cells, tensor grid, x up to +-0.9995): the trace identity sum_(a<b) |K_ab|^2 = R^2 (e^(-2(P+Q)) +
    e^(2P) + e^(2Q)) (lem:tl5-hf-fields (a)) with the program's floats R, P, Q contained in sumK2's enclosure;
    zfr's upper bound against its 16-orbit-point lower bound (the bound's slack at a point); the program's frak z of
    levelJ.py:337, max((|T|^2 + 4|DT|^2)^(1/2), (Kmax^2 + 4 DZ1^2)^(1/2)), for comparison.
(2) the program's own geometry (progfloat.py, g0's geom.py): at interior points and random angles, |K|^2 + 4|D K|^2 for
    K13, K14, K23, K24 and |T|^2 + 4|DT|^2 formed in the real coordinates (x, phi1, phi2) must lie below zfr's upper bound
    (and their maximum over the angles above the lower bound); |K12|, |K34|, max |D K| likewise against DZmax.
(3) cells: random cells of two sizes; the point values at a 3 x 3 x 3 grid inside each cell within the cell's enclosure.
usage: val_g.py SEED [NCELL]"""
import sys, json, time, numpy as np
import cells as CL, tmk as TK, tier2 as T2, tier2g as TG, progfloat as PF
SEED = int(sys.argv[1]); NC = int(sys.argv[2]) if len(sys.argv) > 2 else 12
TK.set_order(3)
bg = CL.Background(SEED)
DZ1 = {1: 2.19, 2: 1.78}[SEED]
res = dict(seed=SEED)
T0 = time.time()
tg = CL.snap(np.array([-0.97, -0.6, -0.1, 0.3, 0.71, 0.93])); sg = CL.snap(np.array([-0.99, -0.4, 0.2, 0.8, 0.999]))
xg = CL.snap(np.array([-0.9995, -0.5, -0.1, 0.1, 0.62, 0.9995]))
boxes = np.array([[[t, t], [s, s], [x, x]] for t in tg for s in sg for x in xg])
B = TG.cell_bounds_all(bg, boxes)
A = T2.cell_bounds(bg, boxes)
g = PF.geom_points(tg, sg, xg, SEED)
tr = g['R'] ** 2 * (np.exp(-2 * (g['P'] + g['Q'])) + np.exp(2 * g['P']) + np.exp(2 * g['Q']))
ok = (tr <= B['sumK2'][0] * (1 + 1e-12)) & (tr >= B['sumK2'][1] * (1 - 1e-12))
pts = dict(n=len(boxes), trace_identity_contained=int(ok.sum()),
           trace_rel_dev=float(np.max(np.abs(0.5 * (B['sumK2'][0] + B['sumK2'][1]) - tr) / tr)),
           zfr_up_over_lo=[float(v) for v in np.quantile(B['zfr'][0] / B['zfr'][1], [0, 0.5, 1])],
           zfr_gram_over_tri=[float(v) for v in np.quantile(B['zfr'][0] / A['zfr'][0], [0, 0.1, 0.5, 0.9, 1])],
           DZmax_gram_over_tri=[float(v) for v in np.quantile(B['DZmax'][0] / A['DZmax'][0], [0, 0.5, 1])],
           cholesky_certified=float(np.mean(B['lamM0_ok'][0])))
# the program's frak z (levelJ.py:336-337): Kmax = R max(e^-(P+Q), e^P, e^Q), DZ1 a record constant
nT = 2 * np.sqrt(g['c'] * g['E2W'])
DTp = PF.fnorm_11(g, PF.cov1(g, g['T'], g['dT']))
Kmax = g['R'] * np.maximum.reduce([np.exp(-(g['P'] + g['Q'])), np.exp(g['P']), np.exp(g['Q'])])
zprog = np.maximum(np.sqrt(nT ** 2 + 4 * DTp ** 2), np.sqrt(Kmax ** 2 + 4 * DZ1 ** 2))
pts['zfr_over_program'] = [float(v) for v in np.quantile(B['zfr'][0] / zprog, [0, 0.1, 0.5, 0.9, 1])]
pts['DT_program_contained'] = int(np.sum((DTp <= A['DT'][0] * (1 + 1e-9)) & (DTp >= A['DT'][1] * (1 - 1e-9))))
res['points'] = pts
print('points:', json.dumps(pts), '%.0fs' % (time.time() - T0), flush=True)

# (2) program geometry at interior points, random angles
rng = np.random.default_rng(11 + SEED)
xi = np.abs(g['x']) < 0.95
nang = 24
viol = 0; vmax = []; lo_ok = 0; dzv = 0; k2v = 0; maxratio = []
for _ in range(nang):
    p1 = rng.uniform(0, 2 * np.pi, len(g['x'])); p2 = rng.uniform(0, 2 * np.pi, len(g['x']))
    best = np.zeros(len(g['x'])); dmax = np.zeros(len(g['x']))
    for nm in ('K13', 'K14', 'K23', 'K24', 'K12', 'K34'):
        nK, dK, _ = PF.field_norms(g, nm, p1, p2)
        best = np.maximum(best, np.sqrt(nK ** 2 + 4 * dK ** 2)); dmax = np.maximum(dmax, dK)
        k2v += int(np.sum(xi & (nK ** 2 > B['K2max'][0] * (1 + 1e-7))))
    viol += int(np.sum(xi & (best > B['zfr'][0] * (1 + 1e-7))))
    dzv += int(np.sum(xi & (dmax > B['DZmax'][0] * (1 + 1e-7))))
    vmax.append(best); maxratio.append(best / B['zfr'][0])
vm = np.max(np.array(vmax), axis=0)
lo_ok = int(np.sum(xi & (vm >= B['zfr'][1] * (1 - 1e-3))))
geo = dict(points=int(xi.sum()), angles=nang, zfr_upper_violations=viol, DZmax_violations=dzv, K2max_violations=k2v,
           max_over_angles_over_upper=[float(v) for v in np.quantile(np.max(np.array(maxratio), axis=0)[xi], [0, 0.5, 1])],
           max_over_angles_ge_lower=lo_ok)
# the 16 orbit angles: max over the four mixed rotations of the program's value against zfrK_lo and zfrK
om = np.zeros(len(g['x']))
for a in range(4):
    for b in range(4):
        p1 = np.full(len(g['x']), a * np.pi / 4); p2 = np.full(len(g['x']), b * np.pi / 4)
        for nm in ('K13', 'K14', 'K23', 'K24'):
            nK, dK, _ = PF.field_norms(g, nm, p1, p2)
            om = np.maximum(om, np.sqrt(nK ** 2 + 4 * dK ** 2))
geo['orbit_max_over_zfrK_lo'] = [float(v) for v in np.quantile((om / B['zfrK_lo'][0])[xi], [0, 0.5, 1])]
geo['orbit_max_over_zfrK_up'] = [float(v) for v in np.quantile((om / B['zfrK'][0])[xi], [0, 0.5, 1])]
exc = B['zfr'][0] > zprog
geo['zfr_exceeds_program_at'] = dict(n=int(exc.sum()), absx=sorted(set(np.round(np.abs(g['x'][exc]), 4).tolist())),
                                     DZmax_there=[float(v) for v in np.quantile(B['DZmax'][0][exc], [0, 1])] if exc.any() else [],
                                     program_DZ1=DZ1)
res['program_geometry'] = geo
print('program geometry:', json.dumps(geo), '%.0fs' % (time.time() - T0), flush=True)

# (3) cells
res['cells'] = {}
for (dt, ds, dx) in [(1 / 16, 1 / 16, 1 / 8), (1 / 64, 1 / 64, 1 / 32)]:
    bx = []
    for _ in range(NC):
        t0 = CL.snap(rng.uniform(-1, 1 - dt)); s0 = CL.snap(rng.uniform(-1, 1 - ds)); x0 = CL.snap(rng.uniform(-1, 1 - dx))
        if x0 < 0 < x0 + dx: x0 = CL.snap(-dx)
        bx.append([[float(t0), float(t0 + dt)], [float(s0), float(s0 + ds)], [float(x0), float(x0 + dx)]])
    bx = np.array(bx)
    t1 = time.time(); Bc = TG.cell_bounds_all(bg, bx); tc = time.time() - t1
    v = {k: 0 for k in ('zfr', 'DZmax', 'sumDZ2', 'sumK2')}; rel = {k: [] for k in ('zfr', 'sumDZ2')}; trat = []
    for i, b in enumerate(bx):
        gr = [CL.snap(np.linspace(b[a, 0], b[a, 1], 3)) for a in range(3)]
        pb = np.array([[[t, t], [s, s], [x, x]] for t in gr[0] for s in gr[1] for x in gr[2]])
        Bp = TG.cell_bounds_all(bg, pb)
        if np.any(Bp['zfr'][1] > Bc['zfr'][0][i] * (1 + 1e-9)) or np.any(Bp['zfr'][0] < Bc['zfr'][1][i] * (1 - 1e-9)): v['zfr'] += 1
        if np.any(Bp['DZK'][1] > Bc['DZmax'][0][i] * (1 + 1e-9)): v['DZmax'] += 1
        for k in ('sumDZ2', 'sumK2'):
            if np.any(Bp[k][1] > Bc[k][0][i] * (1 + 1e-9)) or np.any(Bp[k][0] < Bc[k][1][i] * (1 - 1e-9)): v[k] += 1
        for k in rel:
            rel[k].append((Bc[k][0][i] - Bc[k][1][i]) / max(Bc[k][0][i], 1e-300))
        trat.append(Bc['zfr_tri'][0][i] / Bc['zfr'][0][i])
    key = 'dt=%g ds=%g dx=%g' % (dt, ds, dx)
    res['cells'][key] = dict(n=NC, time_s=tc, violations=v, rel_width_median={k: float(np.median(r)) for k, r in rel.items()},
                             tri_over_gram=[float(np.min(trat)), float(np.median(trat)), float(np.max(trat))],
                             cholesky_certified=float(np.mean(Bc['lamM0_ok'][0])))
    print(key, json.dumps(res['cells'][key]), flush=True)
json.dump(res, open('val_g_s%d.json' % SEED, 'w'), indent=1)
print('done %.0fs' % (time.time() - T0))
