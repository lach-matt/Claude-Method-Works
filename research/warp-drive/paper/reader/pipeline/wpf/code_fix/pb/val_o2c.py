"""RIG-S3-A2, item 2: the order-2 enclosures against the program over a denser point set (8 t x 6 sigma x 10 x = 480 points
per seed, x up to +-0.9995): containment of the program's ||Rcal||, ||C_(.1)||, HS (progfloat = g0's geom.py, pointx.extra
formulas); the program's estimates DZ2 = HS max(nX, Kmax) (levelJ.py:90) and frak z' (levelJ.py:771-773 with the record
constants ZT, DZ1) against the proved values (ratio < 1 means the program's number is below the proved upper bound there,
so not shown to be conservative; ratio against the LOWER bound < 1 means the program's number is provably too small);
the record constants ZT (levelJ.py:718) and DZ1 (levelJ.py:18) against proved LOWER bounds of |D T| and max_Z |D Z|
(dzlo.py): a lower bound above the record constant proves the constant is not a supremum.  usage: val_o2c.py SEED"""
import sys, json, time, numpy as np
import cells as CL, tmk as TK, order2 as O2, progfloat as PF, dzlo
SEED = int(sys.argv[1])
TK.set_order(3)
bg = CL.Background(SEED)
DZ1 = {1: 2.19, 2: 1.78}[SEED]; ZT = {1: 1.41, 2: 0.93}[SEED]
T0 = time.time()
tg = CL.snap(np.linspace(-0.99, 0.99, 8)); sg = CL.snap(np.linspace(-0.99, 0.999, 6))
xg = CL.snap(np.array([-0.9995, -0.98, -0.8, -0.5, -0.15, 0.15, 0.5, 0.8, 0.98, 0.9995]))
boxes = np.array([[[t, t], [s, s], [x, x]] for t in tg for s in sg for x in xg])
B = {}
for i0 in range(0, len(boxes), 160):
    r = O2.cell_bounds2(bg, boxes[i0:i0 + 160])
    for k, v in r.items():
        B.setdefault(k, ([], [])); B[k][0].append(np.ravel(v[0])); B[k][1].append(np.ravel(v[1]))
B = {k: (np.concatenate(v[0]), np.concatenate(v[1])) for k, v in B.items()}
dzl = np.concatenate([dzlo.lower(bg, boxes[i0:i0 + 160]) for i0 in range(0, len(boxes), 160)])
print('enclosures %.0fs' % (time.time() - T0), flush=True)
g = PF.geom_points(tg, sg, xg, SEED)
rc, c1 = PF.rhat_c1(g)
hs = np.sqrt(np.sum(g['Rf'] ** 2, axis=(1, 2, 3, 4)))
def cont(v, ul, tol=1e-9): return int(np.sum((v <= ul[0] * (1 + tol)) & (v >= ul[1] * (1 - tol))))
qn = lambda a: [float(v) for v in np.quantile(a, [0, 0.01, 0.1, 0.5, 0.9, 1])]
res = dict(seed=SEED, n=len(boxes))
for nm, v in (('Rcal', rc), ('C1', c1), ('HS', hs)):
    res[nm] = dict(contained=cont(v, B[nm]), max_rel_width=float(np.max((B[nm][0] - B[nm][1]) / B[nm][0])))
Kmax = g['R'] * np.maximum.reduce([np.exp(-(g['P'] + g['Q'])), np.exp(g['P']), np.exp(g['Q'])])
nX = 2 * np.sqrt(g['c'] * g['E2W'])
DZ2p = hs * np.maximum(nX, Kmax)
res['DZ2_program_over_DDZmax_upper'] = qn(DZ2p / B['DDZmax'][0])
res['DZ2_program_below_DDZmax_upper'] = int(np.sum(DZ2p < B['DDZmax'][0]))
res['DZ2_program_below_DDZmax_lower'] = int(np.sum(DZ2p < B['DDZmax'][1]))
z1p = 3 * np.sqrt(ZT ** 2 + 6 * DZ1 ** 2); z2p = np.sqrt(7) * 2 * DZ2p; zpp = np.sqrt(z1p ** 2 + z2p ** 2)
res['zp_program_over_zp_upper'] = qn(zpp / B['zp'][0])
res['zp_program_below_zp_lower'] = int(np.sum(zpp < B['zp'][1]))
res['DT_lower_over_ZT'] = qn(B['DT'][1] / ZT); res['DT_lower_above_ZT'] = int(np.sum(B['DT'][1] > ZT))
res['DZmax_lower_over_DZ1'] = qn(dzl / DZ1); res['DZmax_lower_above_DZ1'] = int(np.sum(dzl > DZ1))
im = int(np.argmax(dzl))
res['DZmax_lower_max'] = dict(value=float(dzl[im]), point=boxes[im, :, 0].tolist(), upper_there=float(B['DZmax'][0][im]))
res['time_s'] = time.time() - T0
print(json.dumps(res, indent=1))
json.dump(res, open('val_o2c_s%d.json' % SEED, 'w'), indent=1)
