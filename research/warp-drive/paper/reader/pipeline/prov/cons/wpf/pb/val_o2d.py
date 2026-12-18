"""RIG-S3-A2: where val_o2c.py found the program's DZ2 = HS max(nX, Kmax) (levelJ.py:90) below the proved LOWER bound of
max_Z |D^2 Z|, or the proved lower bound of max_Z |D Z| above the record DZ1 (levelJ.py:18), list the points with their
membership of D^kappa for D_A and D* (face.Domain.flags: 'sure' = provably inside).  Same 480 points as val_o2c.py.
usage: val_o2d.py SEED"""
import sys, json, numpy as np
import cells as CL, tmk as TK, order2 as O2, progfloat as PF, dzlo, face as FC
SEED = int(sys.argv[1])
TK.set_order(3)
bg = CL.Background(SEED)
DZ1 = {1: 2.19, 2: 1.78}[SEED]
tg = CL.snap(np.linspace(-0.99, 0.99, 8)); sg = CL.snap(np.linspace(-0.99, 0.999, 6))
xg = CL.snap(np.array([-0.9995, -0.98, -0.8, -0.5, -0.15, 0.15, 0.5, 0.8, 0.98, 0.9995]))
boxes = np.array([[[t, t], [s, s], [x, x]] for t in tg for s in sg for x in xg])
g = PF.geom_points(tg, sg, xg, SEED)
hs = np.sqrt(np.sum(g['Rf'] ** 2, axis=(1, 2, 3, 4)))
Kmax = g['R'] * np.maximum.reduce([np.exp(-(g['P'] + g['Q'])), np.exp(g['P']), np.exp(g['Q'])])
nX = 2 * np.sqrt(g['c'] * g['E2W'])
DZ2p = hs * np.maximum(nX, Kmax)
B = {}
for i0 in range(0, len(boxes), 160):
    r = O2.cell_bounds2(bg, boxes[i0:i0 + 160])
    for k in ('DDZmax', 'DZmax'):
        B.setdefault(k, ([], [])); B[k][0].append(np.ravel(r[k][0])); B[k][1].append(np.ravel(r[k][1]))
B = {k: (np.concatenate(v[0]), np.concatenate(v[1])) for k, v in B.items()}
dzl = np.concatenate([dzlo.lower(bg, boxes[i0:i0 + 160]) for i0 in range(0, len(boxes), 160)])
fl = {d: FC.Domain(d).flags(boxes)[1] for d in ('A', 'S')}
out = dict(seed=SEED, DZ2_below_lower=[], DZmax_lower_above_DZ1=[])
for i in np.nonzero(DZ2p < B['DDZmax'][1])[0]:
    out['DZ2_below_lower'].append(dict(point=boxes[i, :, 0].tolist(), DZ2_program=float(DZ2p[i]), DDZmax=[float(B['DDZmax'][1][i]), float(B['DDZmax'][0][i])],
                                       in_DA=bool(fl['A'][i]), in_Dstar=bool(fl['S'][i])))
for i in np.nonzero(dzl > DZ1)[0]:
    out['DZmax_lower_above_DZ1'].append(dict(point=boxes[i, :, 0].tolist(), lower=float(dzl[i]), upper=float(B['DZmax'][0][i]),
                                             in_DA=bool(fl['A'][i]), in_Dstar=bool(fl['S'][i])))
out['n_in_DA'] = int(fl['A'].sum()); out['n_in_Dstar'] = int(fl['S'].sum())
print(json.dumps(out, indent=1))
json.dump(out, open('val_o2d_s%d.json' % SEED, 'w'), indent=1)
