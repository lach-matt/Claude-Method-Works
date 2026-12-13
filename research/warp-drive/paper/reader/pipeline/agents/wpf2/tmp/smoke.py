import sys, os, time, json, math
sys.path.insert(0, sys.argv[1]); import seta0 as SA
import numpy as np
W = sys.argv[2]
E, M = SA.light_p0(os.environ['WPF1_PROV'])
CS, FC, CL = M['CS'], M['FC'], M['CL']
dom = E.dom
slabs = np.concatenate([[-10.0 - 1e-9], np.linspace(-10.0, dom.US_HI, 4 * 64 + 1)[1:-1], [dom.US_HI + 1e-9]])
t = time.process_time()
import rundigest as RD
dg = RD.store_digest(W + '/store/p70'); sdg = dict(digest=dg['digest'], n_files=dg['n_files'], incomplete=len(dg['incomplete']))
rec, Z, C, zm, cm = SA.bind(W + '/in/wscan_cells_1_choice_cells.npz', W + '/in/cinf_jobC_ksharp.npz', sdg)
print('bind ok', rec['store_digest'], rec['s1'], rec['fx'], cm['theta'], time.process_time() - t, flush=True)
t = time.process_time()
L1, L2, why, d2 = SA.store_lambda(W + '/store/p70', slabs)
print('lambda: refused %d; L1 %s..%s L2 %s..%s; cpu %.1f' % (len(why), np.nanmin(L1), np.nanmax(L1), np.nanmin(L2), np.nanmax(L2), time.process_time() - t), flush=True)
print('why sample', list(why.items())[:2])
nu = SA.nu_ball('1e-05', SA.Fr(11, 16))
lam = np.array([SA.lam2nu(nu, a, b) for a, b in zip(L1, L2)])
print('lam2nu min/max', lam.min(), lam.max(), 'argmax slab', int(np.argmax(lam)))
E.cands = [(0.0, 0.0), (-2.0, 1.0)]
t = time.process_time()
n0, (t0, t1) = SA.n0_cells(dom, CL, 512, 8)
NT4, NT6, Q0, tr0, memb = SA.n0_tables(E, CS, FC, n0, [0, 1], slabs)
print('n0 tables: cells %d, cpu %.1f, NT4[0] min/max %.4g %.4g, empty slabs %d' % (len(n0), time.process_time() - t, NT4[0].min(), NT4[0].max(), sum(len(m) == 0 for m in memb)), flush=True)
print('cover', SA.n0_cover_ok([(b[0,0], b[0,1], b[2,0], b[2,1]) for b in n0], t0, t1))
rng = np.random.default_rng(1); pt = rng.uniform(t0, t1, 32); px = rng.uniform(-1, 1, 32)
print('probe', SA.n0_probe(E, CS, FC, pt, px, NT4, slabs))
# k1 recomputed vs cinf
s1 = rec['s1']
k1 = np.array([SA.k1_ball(C['Ksharp_Krec'][i], C['zp'][i], C['rsharp'][i], nu, s1) for i in range(len(C['boxes']))])
r = k1 / C['k1_0nu']; print('k1 ratio', r.min(), r.max())
