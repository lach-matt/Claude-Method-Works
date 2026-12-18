"""R-WP-CPF: the float at corners of two axis cells of va_s1.json (half-width 2^-6), against the TMK upper ends WP-CPF
recorded for those cells.  Cell 21 (x-centre +0.984375, axis x = +1): its four axis corners at x = 1 - 2^-16, and one
corner at x = 1 - 2^-j, j = 22, 26, 28, 30.  Cell 0 (x = -1 side): one corner at 2^-16 and 2^-30.  FLOAT.
usage: axis.py CODE VA_JSON OUT"""
import sys, json, time
sys.path.insert(0, sys.argv[1])
import ffloat
R = json.load(open(sys.argv[2]))
h = 2.0 ** -6
pts, tag = [], []
c = R['cells'][21]['c']
for st in (-1, 1):
    for ss in (-1, 1):
        pts.append((c[0] + st * h, c[1] + ss * h, 1 - 2.0 ** -16)); tag.append((21, 16, st, ss))
for j in (22, 26, 28, 30):
    pts.append((c[0] + h, c[1] - h, 1 - 2.0 ** -j)); tag.append((21, j, 1, -1))
c0 = R['cells'][0]['c']
for j in (16, 30):
    pts.append((c0[0] + h, c0[1] - h, -1 + 2.0 ** -j)); tag.append((0, j, 1, -1))
t0 = time.process_time()
fl = ffloat.point_F(1, pts, 1)
out = []
for n, (p, tg) in enumerate(zip(pts, tag)):
    v = {k: x for k, x in fl['%d_0' % n].items() if k.startswith(('F_', 'FD_'))}
    U = {k: R['tmk'][k][tg[0]] for k in v if k in R['tmk']}
    r = {k: v[k] / U[k] for k in U}
    out.append(dict(p=p, cell=tg[0], j=tg[1], vals=v, U=U))
    print('cell %2d j=%2d corner (%+d,%+d): max value/U %.4f (%s); F_0_0 %.6g F_1_0 %.6g' % (tg[0], tg[1], tg[2], tg[3],
          max(r.values()), max(r, key=r.get), v['F_0_0'], v['F_1_0']), flush=True)
json.dump(dict(points=out, cpu=time.process_time() - t0), open(sys.argv[3], 'w'))
print('cpu %.1f' % (time.process_time() - t0))
