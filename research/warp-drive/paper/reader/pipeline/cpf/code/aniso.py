"""WP-CPF: which direction drives the width of the m = 0 enclosures.  Boxes of half-widths (2^-a, 2^-b, 2^-c) in
(t, sigma, x) around one centre; TMK upper ends (cpfp, m = 0) and the independent float (ffloat) at the box's eight
corners and centre; prints the excess of each upper end over the largest of the nine values (FLOAT).
usage: aniso.py OUT SEED t,s,x "a,b,c;a,b,c;.." """
import sys, os, time, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memguard, cpfp, ffloat, tmk as TK, cells as CL
TK.set_order(int(os.environ.get('CPF_K', '3')))
cpfp.cpf.DIAG = True                              # both bounds per family (F_0_k_g, F_0_k_v) are kept
out, seed = sys.argv[1], int(sys.argv[2])
c = [float(v) for v in sys.argv[3].split(',')]
W = [tuple(int(v) for v in p.split(',')) for p in sys.argv[4].split(';')]
bx = np.array([[[ci - 2.0 ** -w, ci + 2.0 ** -w] for ci, w in zip(c, ws)] for ws in W])
bg = CL.Background(seed)
c0 = time.process_time(); r = cpfp.cell_F(bg, bx, mmax=0, batch=8); ct = time.process_time() - c0
pts = [tuple(c)]
for ws in W:
    for d in [(a, b, e) for a in (1, -1) for b in (1, -1) for e in (1, -1)]:
        pts.append(tuple(ci + di * 2.0 ** -w for ci, di, w in zip(c, d, ws)))
c0 = time.process_time(); fl = ffloat.point_F(seed, pts, 0); cf = time.process_time() - c0
V = [fl['%d_0' % j] for j in range(len(pts))]
res = dict(seed=seed, c=c, W=W, tmk={k: v.tolist() for k, v in r.items()}, float=V, pts=pts, cpu_tmk=ct, cpu_float=cf)
json.dump(res, open(out, 'w'))
for q in ['F_0_p', 'F_0_m', 'F_0_par', 'F_0_0', 'FD_0']:
    line = []
    for i, ws in enumerate(W):
        vals = [V[0][q]] + [V[1 + 8 * i + j][q] for j in range(8)]
        kg = q + '_g' if q != 'FD_0' else 'F_0_D_g'
        g = r[kg][i] if kg in r else float('nan')
        line.append('(%d,%d,%d) %.3f%%/%.3f%% [Gram %.3f%%]' % (ws + (100 * (r[q][i] / max(vals) - 1), 100 * (max(vals) / V[0][q] - 1), 100 * (g / max(vals) - 1))))
    print('%-8s' % q, '  '.join(line))
print('cpu tmk %.1f float %.1f' % (ct, cf))
