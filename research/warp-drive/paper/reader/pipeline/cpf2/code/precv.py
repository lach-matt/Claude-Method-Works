"""precision against the floats: for boxes of half-width 2^-k around a point, the enclosures (cpl.py) and the largest
(smallest, for lower ends) float value at the 27 points centre + 0.9 * 2^-k * {-1, 0, 1}^3: mexact (M, H) and bfloat
(B, weights, scalars).  enc / max27 - 1 bounds the overestimate against the supremum over the box from above (FLOAT).
usage: precv.py SEED CASE t,s,x k1,k2,...   (prints JSON; writes mexact's chunks to ref/mex/rig/outv/)"""
import sys, os, json, time, subprocess, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cpl, cells as CL, bfloat as BF
import tmk as TK
TK.set_order(3)
W = os.path.dirname(HERE); RIG = os.path.join(W, 'ref', 'mex', 'rig')
seed = int(sys.argv[1]); case = sys.argv[2]
c = np.round(np.array([float(v) for v in sys.argv[3].split(',')]) / 2.0 ** -24) * 2.0 ** -24
ks = [int(k) for k in sys.argv[4].split(',')]
tag = '%s_%s' % (case, '_'.join('%.6f' % v for v in c))
bg = CL.Background(seed)
out = dict(seed=seed, case=case, centre=c.tolist(), ks=ks, rows={})
mp = {'Mf': 'M_%d', 'Mp': 'M_%d_p', 'Mm': 'M_%d_m', 'Mpar': 'M_%d_par', 'H': 'H_%d'}
for k in ks:
    d = 0.9 * 2.0 ** -k
    g = lambda x: np.array([x - d, x, x + d])
    gfile = os.path.join(RIG, 'grids', 'pv_%s_k%d.npz' % (tag, k)); os.makedirs(os.path.dirname(gfile), exist_ok=True)
    np.savez(gfile, tg=g(c[0]), sg=g(c[1]), xg=g(c[2]))
    t0 = time.process_time()
    bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
    r = cpl.cell_quantities(bg, bx, [case], N=4, mmax=3, want=('M', 'B'))
    tc = time.process_time() - t0
    env = dict(os.environ, MEX_OUT='outv', MEX_BS='3')
    subprocess.run([sys.executable, 'mexact.py', str(seed), gfile, '0', '3'], cwd=RIG, env=env, check=True, capture_output=True)
    mx = {}
    gname = os.path.splitext(os.path.basename(gfile))[0]
    for ci in range(3):
        Z = np.load(os.path.join(RIG, 'outv', 's%d_%s_c%04d.npz' % (seed, gname, ci)))
        for q in mp:
            mx[q] = np.maximum(mx.get(q, -np.inf), Z[q].max(1))
    pts = [tuple(c + d * np.array(s)) for s in itertools.product((-1, 0, 1), repeat=3)]
    fl = BF.run(seed, pts, [case])
    rows = {}
    for q, f in mp.items():
        for m in range(4):
            rows[f % m] = (float(r[f % m][0]), float(mx[q][m]))
    for key in [kk for kk in fl[0] if (kk.startswith('B_') and 'noxterm' not in kk)] + ['sqcO3']:
        rows[key] = (float(r[key][0]), max(p[key] for p in fl))
    for key in ('Eo_3_' + case, 'Ei_3_' + case):
        rows[key] = (float(r[key][0]), min(p[key] for p in fl))
    rows['T_lo'] = (float(r['T_lo'][0]), min(p['T'] for p in fl))
    out['rows'][k] = dict(cpu_enclosure=tc, q=rows)
print(json.dumps(out))
