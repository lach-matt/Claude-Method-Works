import json, numpy as np, indep as I
from fractions import Fraction as F
CL = {(1,'A'): (4.086425175804162, 4.0940899094718874), (2,'A'): (3.9330716208434344, 3.972145752249716),
      (1,'S'): (17.092576079096624, 17.12363321387851), (2,'S'): (20.538236579996717, 20.67545156596435)}
for (seed, dom), (L, Ub) in CL.items():
    US = -2.0 if dom == 'A' else -1.1; fl = I.Fields(seed); d = json.load(open('sample_%d%s.json' % (seed, dom)))
    out = []
    for val, (u, v, x), ok, st in d['local']:
        viol = u + 0.01 * (v - 0.5) - US
        up = u - max(viol, 0.0) - 1e-15                    # pull back onto tau1 <= u*
        up = min(up, US)
        assert up + 0.01 * (v - 0.5) <= US and v + 0.01 * (up + 10) <= 3.5 and -1 <= x <= 1 and up >= -10
        out.append((float(I.rnorm_uvx(fl, up, v, x)), viol, val))
    out.sort(reverse=True)
    m = out[0]
    print('(%d,%s): best feasible local max %.9f (tau1 violation before projection %.1e, unprojected %.9f);  L=%.6f  U=%.6f  in [L,U]: %s; (max-L)/L=%.2e, (U-max)/max=%.2e'
          % (seed, dom, m[0], m[1], m[2], L, Ub, L <= m[0] <= Ub, (m[0] - L) / L, (Ub - m[0]) / m[0]))
