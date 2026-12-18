"""RIG-LIE2: at the final L points of the four cases, the T-word lower end and the all-word upper end of k3 (nodeval,
full mode; the upper end is the triangle bound over the fibre at that point), and D^kappa membership."""
import json, numpy as np
import nodeval as NV
PTS = {'1A': [-0.02793687288353064, -0.31499999999999995, -1.0], '1S': [0.9384120229475046, -0.00899999999999998, -1.0],
       '2A': [-0.028763335247105837, -0.18964817766693026, 0.999], '2S': [0.9497351680793475, -0.20164817766693022, 1.0]}
out = {}
for seed in (1, 2):
    cases = [c for c in PTS if int(c[0]) == seed]
    P = np.array([PTS[c] for c in cases])
    res = NV.evaluate(seed, P, 'full')
    for i, c in enumerate(cases):
        lo, up = NV.k3_bounds(res, seed, c[1])
        may, sure = NV.in_dkappa(seed, c[1], P)
        out[c] = dict(p=PTS[c], in_Dkappa=bool(sure[i]), k3_lower_T=float(lo[i]), k3_upper=float(up[i]),
                      low=NV.letters_table(res, i, 'low'), upp=NV.letters_table(res, i, 'upp'))
        print(c, out[c]['p'], 'in D^kappa', out[c]['in_Dkappa'], 'k3 in [%.2f, %.2f]' % (lo[i], up[i]), flush=True)
json.dump(out, open('finalpts.json', 'w'), indent=1)
