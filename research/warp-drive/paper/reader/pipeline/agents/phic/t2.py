import sys, time, math, json, numpy as np
sys.path.insert(0, '.')
import val as VL
cells = np.load(sys.argv[1])['cells']; seed = int(sys.argv[2]); lay = sys.argv[3]; el = (int(sys.argv[4]), int(sys.argv[5])); tag = sys.argv[6]
recs = VL.run_gres(seed, cells.tolist(), lay, tag)
res = []
for ic in range(len(cells)):
    d = {}
    for mu in (1.0, {('A', 1): 1e-5, ('A', 2): 3e-5, ('S1', 1): 1e-6, ('S2', 2): 3e-6}[(lay, seed)]):
        for key in ('v4_Gmax', 'v5_Gmax', 'v4_Gw', 'v5_Gw'):
            m = VL.node_max(recs[ic], el, mu, key)
            d['%g|%s' % (mu, key)] = None if m is None else [float(x) for x in m]
    res.append(d)
json.dump(res, open('out/gres_%s.json' % tag, 'w'), indent=1)
print(json.dumps(res[0])[:800])
