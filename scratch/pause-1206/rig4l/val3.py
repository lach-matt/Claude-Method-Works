"""RIG-COND task 1 check: the closed-form |R^| (rnew, float) against rhat/geom's coordinate formula (float) at RIG-S1's
node sets.  usage: val3.py SEED NODESET [TEND]   (D_A: dA2, dense2 with t <= t(-2)^; D*: dS15)"""
import sys, json, time, numpy as np
sys.path.insert(0, '../g0')
import sources as S0, geom as GE, jets as J0
import cells as CL, rnew as RN
seed = int(sys.argv[1]); nd = sys.argv[2]; tend = float(sys.argv[3]) if len(sys.argv) > 3 else 9.0
Z = np.load(CL.APP[seed]); Cd = {k: Z[k] for k in Z.files}
g = np.load('../rig/%s/grid.npz' % nd); tg, sg, xg = g['tg'], g['sg'], g['xg']
tg = tg[tg <= tend]
T0 = time.time()
rel = []; recs = []
for t in tg:
    Ff, U, V, X = S0.approx_from_cheb(Cd, CL.CHART, np.array([t]), sg, xg, 2)
    gj, b, E2W = GE.metric_jets(Ff, J0.Jet.var(2, X, 2), 2); D = GE.deriv_arrays(gj, 2, 2)
    Gi, Gam, Rdn, dGam = GE.riemann(D[0], D[1], D[2]); c = 0.5 * (1 - 1 / U.ravel() ** 2)
    E, nX = GE.frame(D[0], c, b.val.ravel(), E2W.val.ravel())
    ref = np.sqrt((GE.to_frame4(Rdn, E) ** 2).reshape(len(c), -1).sum(axis=1)).reshape(U.shape)
    new = RN.rnorm_float(Ff, X, U)
    r = np.abs(new - ref) / ref
    rel.append(r.ravel())
    k = np.argmax(r)
    recs.append((float(r.ravel()[k]), float(U.ravel()[k]), float(V.ravel()[k]), float(X.ravel()[k]), float(ref.ravel()[k]), float(new.ravel()[k])))
rel = np.concatenate(rel)
xs = np.abs(np.broadcast_to(xg[None, None, :], (len(tg), len(sg), len(xg)))).ravel()
out = {'seed': seed, 'nodes': nd, 'n': int(rel.size), 'max_rel': float(rel.max()), 'median_rel': float(np.median(rel)),
       'frac_gt_1e-10': float((rel > 1e-10).mean()), 'max_rel_absx_le_0.99': float(rel[xs <= 0.99].max()),
       'max_rel_absx_gt_0.99': float(rel[xs > 0.99].max()) if (xs > 0.99).any() else None,
       'worst': sorted(recs, reverse=True)[:5], 'time_s': time.time() - T0}
print(json.dumps(out, indent=1))
json.dump(out, open('val3_s%d_%s.json' % (seed, nd), 'w'), indent=1)
