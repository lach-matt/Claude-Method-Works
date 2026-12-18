"""WP-CPF2 (B): how F_0_0 (and the other m = 0 quantities) behave approaching the axis x = -1 at fixed (t, sigma): the
engine's centre values (FLOAT) on boxes of half-width 2^-34 at x = -1 + d for d = 2^-30 .. 2^-6, and the enclosure of
the leaf split in x only (4 and 16 parts) and in x and sigma, to bracket the leaf's supremum from above.
usage: axisprobe.py RUN OUT.json t,s LEAFBOX_JSON"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pbg
import numpy as np
import memguard, cpfq, cpfsplit, tmk as TK
run, out = sys.argv[1], sys.argv[2]
t, s = [float(v) for v in sys.argv[3].split(',')]
leaf = np.array(json.loads(sys.argv[4]), float)
Z0 = np.load(os.path.join(run, 'levels', 'L00.npz'))
bg, cfg = pbg.store_bg(run, Z0['elem'][0])
TK.set_order(cfg['K'])
e = 2.0 ** -34
ds = [2.0 ** -k for k in (30, 26, 22, 18, 16, 14, 12, 10, 9, 8, 6)]
bx = np.array([[[t - e, t + e], [s - e, s + e], [-1 + d - e, -1 + d + e]] for d in ds])
c0 = time.process_time()
fv = cpfq.cell_F(bg, bx, mmax=0, batch=8, centres=True)
res = dict(t=t, s=s, d=ds, centre={k: [float(x) for x in v] for k, v in fv.items()}, cpu_centres=time.process_time() - c0)
for k in ('F_0_0', 'F_0_par', 'FD_0'):
    print(k, ' '.join('%.10g' % x for x in fv[k]), flush=True)
# the leaf cut in x (and sigma): the largest sub-box upper end, an upper bound of the leaf's sup closer to it


def xsplit(box, nx, ns):
    out = []
    for (x0, x1) in cpfsplit.edges(box[2, 0], box[2, 1], nx):
        for (s0, s1) in cpfsplit.edges(box[1, 0], box[1, 1], ns):
            out.append([[box[0, 0], box[0, 1]], [s0, s1], [x0, x1]])
    return np.array(out)


res['split'] = {}
for nx, ns in ((1, 1), (4, 1), (16, 1), (4, 4)):
    c0 = time.process_time()
    sb = xsplit(leaf, nx, ns)
    U = cpfq.cell_F(bg, sb, mmax=0, batch=8)
    r = {k: float(np.max(v)) for k, v in U.items()}
    r['cpu'] = time.process_time() - c0
    r['argmax_F_0_0'] = sb[int(np.argmax(U['F_0_0']))].tolist()
    res['split']['%d,%d' % (nx, ns)] = r
    print('x %d sigma %d: F_0_0 %.10g F_0_par %.10g FD_0 %.10g cpu %.1f' % (nx, ns, r['F_0_0'], r['F_0_par'], r['FD_0'], r['cpu']), flush=True)
    json.dump(res, open(out, 'w'), indent=1)
res['complete'] = 1
json.dump(res, open(out, 'w'), indent=1)
