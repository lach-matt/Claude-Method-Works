"""R-WP-CPF: the float (seed 1) at the centre and the eight corners of pilot cell 936 (centre (-0.0625, -0.3125, -0.9375),
half-width 2^-4; the x = -1 corners 2^-16 inside), m <= 1; then m <= 2 at the corner with the largest F_1_0.  FLOAT.
Against the level-0 upper ends WP-CPF reports for the cell (F_0_0 81.7, F_1_0 1345, F_2_0 44,124).  usage: c936.py CODE OUT"""
import sys, json, time, itertools
sys.path.insert(0, sys.argv[1])
import ffloat
c = (-0.0625, -0.3125, -0.9375); h = 0.0625
pts = [c] + [(c[0] + a * h, c[1] + b * h, (-1 + 2.0 ** -16) if g < 0 else c[2] + h) for a, b, g in itertools.product((-1, 1), repeat=3)]
t0 = time.process_time()
fl = ffloat.point_F(1, pts, 1)
res = []
for n, p in enumerate(pts):
    v = {k: x for k, x in fl['%d_0' % n].items() if k.startswith(('F_', 'FD_'))}
    res.append(dict(p=p, vals=v))
    print('%-40s F_0_0 %9.4f  F_1_0 %10.4f  FD_1 %9.4f' % (str(p), v['F_0_0'], v['F_1_0'], v['FD_1']), flush=True)
mx = max(range(len(pts)), key=lambda n: res[n]['vals']['F_1_0'])
print('max over the 9 points: F_0_0 %.4f, F_1_0 %.4f' % (max(r['vals']['F_0_0'] for r in res), res[mx]['vals']['F_1_0']))
t1 = time.process_time()
f2 = ffloat.point_F(1, [pts[mx]], 2)
v2 = {k: x for k, x in f2['0_0'].items() if k.startswith(('F_2', 'FD_2'))}
print('m <= 2 at', pts[mx], {k: round(x, 4) for k, x in v2.items()}, 'cpu %.1f' % (time.process_time() - t1))
json.dump(dict(points=res, m2=dict(p=pts[mx], vals=v2), cpu=time.process_time() - t0), open(sys.argv[2], 'w'))
print('cpu %.1f' % (time.process_time() - t0))
