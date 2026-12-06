"""RIG-S3-A2: the one seed-2 point of val_o2.py where sum |D^2 K_ab|^2 from central differences of the program's rotation fields
falls outside the enclosure by more than the 1e-5 tolerance: is it the differencing?  The reference is recomputed with the
second-difference step h2 in {4e-4, 2e-4, 1e-4, 5e-5} (h1 likewise) and Richardson-extrapolated (error O(h^2)), and compared
with the order-2 enclosure at the same points.  usage: val_o2b.py SEED"""
import sys, json, numpy as np
import cells as CL, cells3 as C3, tmk as TK, order2 as O2, progfloat as PF
SEED = int(sys.argv[1])
TK.set_order(3)
bg = CL.Background(SEED)
tg = CL.snap(np.array([-0.97, -0.3, 0.4, 0.93])); sg = CL.snap(np.array([-0.95, 0.1, 0.999]))
xg = CL.snap(np.array([-0.9995, -0.6, -0.05, 0.05, 0.5, 0.9995]))
boxes = np.array([[[t, t], [s, s], [x, x]] for t in tg for s in sg for x in xg])
B = O2.cell_bounds2(bg, boxes)
g = PF.geom_points(tg, sg, xg, SEED)
rng = np.random.default_rng(7 + SEED)
p1 = rng.uniform(0, 2 * np.pi, len(g['x'])); p2 = rng.uniform(0, 2 * np.pi, len(g['x']))   # the angles of val_o2.py
xi = np.abs(g['x']) < 0.95
ref = {}
for h2 in (4e-4, 2e-4, 1e-4, 5e-5):
    s = 0
    for nm in ('K12', 'K34', 'K13', 'K14', 'K23', 'K24'):
        a, b = int(nm[1]), int(nm[2])
        V, dV, ddV = PF.kjet(a, b, g['x'], p1, p2, h1=h2 / 10, h2=h2)
        s = s + PF.fnorm_21(g, PF.cov2(g, V, dV, ddV)) ** 2
    ref[h2] = s
rich = (4 * ref[1e-4] - ref[2e-4]) / 3
up, lo = B['sumDDK2']
out = {}
for k, v in list(ref.items()) + [('richardson(1e-4, 2e-4)', rich)]:
    dev = (v - 0.5 * (up + lo)) / np.abs(0.5 * (up + lo))
    out[str(k)] = dict(max_rel_dev_interior=float(np.max(np.abs(dev[xi]))), outside_interior=int(np.sum(xi & ((v > up) | (v < lo)))),
                       worst_index=int(np.argmax(np.abs(dev) * xi)))
w = out['0.0001']['worst_index']
out['worst_point'] = dict(t=float(g['t'][w]) if 't' in g else None, x=float(g['x'][w]), enclosure=[float(lo[w]), float(up[w])],
                          refs={str(k): float(v[w]) for k, v in ref.items()}, richardson=float(rich[w]))
print(json.dumps(out, indent=1))
json.dump(out, open('val_o2b_s%d.json' % SEED, 'w'), indent=1)
