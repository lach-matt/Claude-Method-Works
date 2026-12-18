"""WP-CPF2 (B): the module's own counts at the level-5 axis leaves at v = 1/2 (x = -1 and x = +1), as cpfmod2 would
compute them (cpfsplit.counts with the recommended aS, aT, MAXSUB, aX; split_max with nx): the largest sub-box upper end
against FLOAT, the engine's centre values approaching the axis at the leaf's (t, sigma) corner of largest F_0_0
(x = -1 + d or 1 - d, d = 2^-30 .. 2^-9) and at the 8 corners and centre (x kept 2^-16 inside the axis).
usage: axisplus.py RUN SPLIT_M0.json OUT.json aS,aT,MAXSUB,aX"""
import sys, os, json, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pbg
import numpy as np
import memguard, cpfq, cpfsplit, tmk as TK
run, src, out = sys.argv[1:4]
aS, aT, MS, aX = [float(v) for v in sys.argv[4].split(',')]
S = json.load(open(src))
Z0 = np.load(os.path.join(run, 'levels', 'L00.npz'))
bg, cfg = pbg.store_bg(run, Z0['elem'][0])
TK.set_order(cfg['K'])
e = 2.0 ** -34
res = dict(src=src, setting=[aS, aT, MS, aX], leaves=[])
for L in S['leaves']:
    b = np.array(L['box'])
    if not (b[2, 0] == -1.0 or b[2, 1] == 1.0):
        continue
    ns, nt, nx = cpfsplit.counts(b[None], aS, aT, int(MS), aX=aX)
    c0 = time.process_time()
    u, nsub = cpfsplit.split_max(lambda sb: cpfq.cell_F(bg, sb, mmax=0, batch=8), b[None], ns, nt, nx)
    cpu = time.process_time() - c0
    own = cpfq.cell_F(bg, b[None], mmax=0, batch=8)
    t, s = b[0, 1], b[1, 1]                                  # the corner of largest F_0_0 in split_m0 (upper t, upper sigma)
    ds = [2.0 ** -k for k in (30, 24, 18, 16, 14, 12, 10, 9)]
    xs = [(-1 + d) if b[2, 0] == -1.0 else (1 - d) for d in ds]
    bx = np.array([[[t - e, t + e], [s - e, s + e], [x - e, x + e]] for x in xs])
    fa = cpfq.cell_F(bg, bx, mmax=0, batch=8, centres=True)
    P = list(itertools.product(*[(lo, hi) for lo, hi in b])) + [tuple(0.5 * (b[:, 0] + b[:, 1]))]
    P = [(p0, p1, min(max(p2, -1 + 2.0 ** -16), 1 - 2.0 ** -16)) for p0, p1, p2 in P]
    bp = np.array([[[p[0] - e, p[0] + e], [p[1] - e, p[1] + e], [p[2] - e, p[2] + e]] for p in P])
    fp = cpfq.cell_F(bg, bp, mmax=0, batch=8, centres=True)
    r = dict(x=L['x'], box=b.tolist(), counts=[int(ns[0]), int(nt[0]), int(nx[0])], nsub=int(nsub), cpu=cpu, quantities={})
    for k in u:
        fmax = max(float(np.max(fa[k])), float(np.max(fp[k])))
        r['quantities'][k] = dict(own=float(own[k][0]), split=float(u[k][0]), module=min(float(own[k][0]), float(u[k][0])),
                                  float_max=fmax, float_axis=[float(v) for v in fa[k]],
                                  excess_pct=100.0 * (min(float(own[k][0]), float(u[k][0])) / fmax - 1))
    res['leaves'].append(r)
    print('x %.3f counts %s nsub %d cpu %.1f  ' % (L['x'], r['counts'], nsub, cpu) +
          '  '.join('%s %.3f%%' % (k, q['excess_pct']) for k, q in r['quantities'].items()), flush=True)
    json.dump(res, open(out, 'w'), indent=1)
res['complete'] = 1
json.dump(res, open(out, 'w'), indent=1)
